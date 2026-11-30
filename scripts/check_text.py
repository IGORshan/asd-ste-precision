#!/usr/bin/env python3
"""Review a Chinese or English rewrite without editing it or calling a model."""
import argparse
import json
from pathlib import Path
import sys

from precision_checks import add_options, check, options, render


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='UTF-8 Markdown/text output to check')
    parser.add_argument('--source', type=Path, help='Original text for comparison prompts')
    parser.add_argument('--task', default='Rewrite in S for quick reference.')
    parser.add_argument('--language', choices=('auto', 'zh', 'en'), default='auto')
    parser.add_argument('--protect', action='append', default=[], help='Exact literal required by the task; requires --source')
    add_options(parser)
    args = parser.parse_args(argv)
    try:
        settings = options(args.language, args.text_type, args.skip_rule, args.zh_attention)
        report = check(args.output.read_text(encoding='utf-8'),
                       args.source.read_text(encoding='utf-8') if args.source else None,
                       args.task, settings, args.protect)
        print(json.dumps(report, ensure_ascii=False, indent=2) if args.format == 'json' else render(report))
        return 1 if report['counts']['error'] else 0
    except (OSError, UnicodeError, ValueError) as error:
        failure = {'schema_version': 1, 'status': 'not_checked', 'execution_error': str(error)}
        print(json.dumps(failure, ensure_ascii=False) if args.format == 'json' else 'Not checked: ' + str(error))
        return 2


if __name__ == '__main__':
    sys.exit(main())
