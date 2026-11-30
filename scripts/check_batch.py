#!/usr/bin/env python3
"""Check saved rewrites and compare findings with an earlier compatible report."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

from precision_checks import RULES, VERSION, add_options, check, digest, load_json, options, render, validate_case


def case_digest(case):
    return digest(json.dumps(case, ensure_ascii=False, sort_keys=True))


def finding_key(finding):
    return (finding['rule'], finding['severity'], finding['message'],
            tuple((e['side'], e['text']) for e in finding['evidence']))


def validate_saved_report(entry):
    report = entry.get('report')
    if not isinstance(report, dict) or report.get('status') not in ('blocked', 'checks_completed'):
        raise ValueError('Baseline contains an unchecked case')
    inputs = report.get('inputs')
    if not isinstance(inputs, dict) or not isinstance(inputs.get('output'), str):
        raise ValueError('Baseline output is missing')
    if entry.get('output_sha256') != digest(inputs['output']):
        raise ValueError('Baseline output checksum differs')
    findings = report.get('findings')
    if not isinstance(findings, list):
        raise ValueError('Baseline findings must be a list')
    for finding in findings:
        if (not isinstance(finding, dict) or finding.get('rule') not in RULES
                or finding.get('severity') not in ('error', 'review', 'advisory')
                or not isinstance(finding.get('message'), str)
                or not isinstance(finding.get('evidence'), list)):
            raise ValueError('Malformed baseline finding')
        for evidence in finding['evidence']:
            if not isinstance(evidence, dict) or evidence.get('side') not in ('source', 'output'):
                raise ValueError('Malformed baseline evidence')
            text = inputs.get(evidence['side'])
            start, end = evidence.get('start'), evidence.get('end')
            if (not isinstance(text, str) or type(start) is not int or type(end) is not int
                    or not 0 <= start < end <= len(text) or text[start:end] != evidence.get('text')):
                raise ValueError('Baseline evidence does not match its text')


def compare(current, previous):
    if not isinstance(previous, dict) or previous.get('schema_version') != 1 or previous.get('checker_version') != VERSION:
        raise ValueError('Baseline has an unsupported report/checker version')
    if previous.get('settings') != current['settings']:
        raise ValueError('Baseline settings differ; run both output sets with the same checks')
    old_cases = previous.get('cases')
    if not isinstance(old_cases, list) or any(not isinstance(c, dict) or not isinstance(c.get('id'), str) for c in old_cases):
        raise ValueError('Baseline cases are invalid')
    old = {c['id']: c for c in old_cases}
    if len(old) != len(old_cases) or set(old) != {c['id'] for c in current['cases']}:
        raise ValueError('Baseline case inventory differs')
    changes = []
    for case in current['cases']:
        before = old[case['id']]
        if before.get('context_sha256') != case['context_sha256']:
            raise ValueError('Baseline source/task/criteria changed: ' + case['id'])
        validate_saved_report(before)
        if 'report' not in case:
            changes.append({'id': case['id'], 'status': 'not_comparable'})
            continue
        if any(before['report']['inputs'].get(key) != case['report']['inputs'][key] for key in ('source', 'task')):
            raise ValueError('Baseline input context differs: ' + case['id'])
        try:
            left = Counter(finding_key(f) for f in before['report']['findings'])
            right = Counter(finding_key(f) for f in case['report']['findings'])
        except (KeyError, TypeError) as error:
            raise ValueError('Malformed baseline findings') from error
        changes.append({'id': case['id'], 'status': 'compared',
                        'introduced': [{'rule': k[0], 'severity': k[1], 'count': n} for k, n in sorted((right - left).items())],
                        'resolved': [{'rule': k[0], 'severity': k[1], 'count': n} for k, n in sorted((left - right).items())]})
    return changes


def run(cases_path, outputs_dir, settings, baseline=None):
    catalog = load_json(cases_path)
    if not isinstance(catalog, dict) or set(catalog) != {'schema_version', 'cases'} or catalog['schema_version'] != 1:
        raise ValueError('Expected a version 1 case catalog')
    cases = catalog['cases']
    if not isinstance(cases, list) or not cases:
        raise ValueError('The case catalog is empty or invalid')
    seen = set()
    for case in cases:
        validate_case(case)
        if case['id'] in seen:
            raise ValueError('Duplicate case ID: ' + case['id'])
        seen.add(case['id'])
    results = []
    for case in cases:
        result = {'id': case['id'], 'context_sha256': case_digest(case)}
        path = outputs_dir / (case['id'] + '.md')
        try:
            if path.is_symlink():
                raise ValueError('Output symlinks are not accepted: ' + str(path))
            output = path.read_text(encoding='utf-8')
            result['report'] = check(output, settings=settings, case=case)
            result['output_sha256'] = digest(output)
        except (OSError, UnicodeError, ValueError) as error:
            result['execution_error'] = str(error)
        results.append(result)
    failures = sum('execution_error' in c for c in results)
    blocked = sum(c.get('report', {}).get('status') == 'blocked' for c in results)
    report = {'schema_version': 1, 'checker_version': VERSION, 'settings': settings,
              'status': 'incomplete' if failures else 'blocked' if blocked else 'checks_completed',
              'summary': {'expected': len(cases), 'checked': len(cases) - failures,
                          'execution_errors': failures, 'blocked': blocked,
                          'semantic_reviews_pending': len(cases) - failures},
              'cases': results}
    if baseline is not None:
        report['comparison'] = compare(report, load_json(baseline))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cases', type=Path, default=Path(__file__).resolve().parents[1] / 'evals/cases.json')
    parser.add_argument('--outputs', type=Path, required=True, help='Directory containing <case-id>.md files')
    parser.add_argument('--baseline', type=Path, help='Earlier JSON report using identical cases and checker settings')
    add_options(parser)
    args = parser.parse_args(argv)
    try:
        settings = options('auto', args.text_type, args.skip_rule, args.zh_attention)
        report = run(args.cases, args.outputs, settings, args.baseline)
        if args.format == 'json':
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            print(report['status'] + ': ' + json.dumps(report['summary']))
            for case in report['cases']:
                print('\n' + case['id'])
                print('Not checked: ' + case['execution_error'] if 'execution_error' in case else render(case['report']))
            if 'comparison' in report:
                print('\nFinding changes (not quality scores):')
                print(json.dumps(report['comparison'], indent=2))
        return 2 if report['summary']['execution_errors'] else 1 if report['summary']['blocked'] else 0
    except (OSError, UnicodeError, ValueError) as error:
        failure = {'schema_version': 1, 'status': 'not_checked', 'execution_error': str(error)}
        print(json.dumps(failure, ensure_ascii=False) if args.format == 'json' else 'Not checked: ' + str(error))
        return 2


if __name__ == '__main__':
    sys.exit(main())
