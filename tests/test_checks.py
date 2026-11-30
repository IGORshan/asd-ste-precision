"""Regression tests for checker behavior, not LLM quality scores."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from precision_checks import check, load_json, mask_prose, options, sentences, validate_case
import check_batch


def rules(report):
    return {f['rule'] for f in report['findings']}


class TextChecks(unittest.TestCase):
    def test_permission_maximum_and_uncertainty_are_review_prompts(self):
        for source, output, expected in [
            ('管理员可以重试，最多2次。', '管理员必须重试2次。', {'obligation-change', 'limit-change'}),
            ('The request may have failed.', 'The request failed.', {'uncertainty-change'}),
            ('Do not delete the backup.', 'Delete the backup.', {'negation-change'}),
            ('No immediate retry is allowed.', 'An immediate retry is allowed.', {'negation-change'}),
            ('授权失败不触发重试。', '授权失败触发重试。', {'negation-change'}),
            ('Use at least 3 copies.', 'Use at most 3 copies.', {'limit-change'}),
        ]:
            with self.subTest(source=source):
                report = check(output, source)
                self.assertTrue(expected <= rules(report))
                self.assertEqual(report['counts']['error'], 0)
                self.assertEqual(report['semantic_review']['status'], 'required')

    def test_equivalent_numbers_and_units(self):
        for source, output in [
            ('等待60秒。', '等待1分钟。'),
            ('保留三百条记录。', '保留300条记录。'),
            ('The timeout is 2.5 seconds.', 'Use a 2500 ms timeout.'),
            ('Keep it for seven days.', 'Keep it for 1 week.'),
            ('Retry limit: three.', 'Retry limit: 3.'),
            ('Store 1 KB.', 'Store 1000 bytes.'),
            ('Process ninety-nine requests.', 'Process 99 requests.'),
        ]:
            with self.subTest(source=source):
                self.assertNotIn('number-change', rules(check(output, source)))

    def test_number_change_reports_original_positions(self):
        source = '说明\n\n等待60秒，然后重试。'
        output = '# 操作\n\n等待1秒，然后重试。'
        finding = next(f for f in check(output, source)['findings'] if f['rule'] == 'number-change')
        self.assertEqual([e['text'] for e in finding['evidence']], ['60秒', '1秒'])
        for evidence in finding['evidence']:
            text = source if evidence['side'] == 'source' else output
            self.assertEqual(text[evidence['start']:evidence['end']], evidence['text'])
            self.assertEqual(evidence['line'], 3)
            self.assertEqual(evidence['column'], 3)

    def test_unit_dimension_and_binary_units_are_not_conflated(self):
        for source, output in [('Wait 3 seconds.', 'Wait 3 minutes.'),
                               ('Store 1 KiB.', 'Store 1000 bytes.'),
                               ('Store 3 bytes.', 'Store 3 records.')]:
            with self.subTest(source=source):
                self.assertIn('number-change', rules(check(output, source)))

    def test_storage_bit_and_byte_case_is_significant(self):
        self.assertIn('number-change', rules(check('Transfer 1 Mb.', 'Transfer 1 MB.')))
        self.assertNotIn('number-change', rules(check('Transfer 8000 bits.', 'Transfer 1 KB.')))
        self.assertNotIn('number-change', rules(check('Transfer 1024 bytes.', 'Transfer 1 KiB.')))

    def test_optional_detail_is_not_inferred_from_omission(self):
        case = load_json(ROOT / 'evals/cases.json')['cases'][0]
        accepted = (ROOT / 'evals/fixtures/accepted/zh-01.md').read_text()
        self.assertNotIn('number-change', rules(check(accepted, case=case)))
        self.assertIn('number-change', rules(check(accepted, case['source'])))
        # Keeping an optional number must not be reported as a new number either.
        self.assertNotIn('number-change', rules(check(case['source'], case=case)))

    def test_no_findings_does_not_certify_semantics(self):
        source = 'Alice can export. Bob can import.'
        report = check('Bob can export. Alice can import.', source)
        self.assertEqual(report['counts']['error'], 0)
        self.assertNotEqual(report['status'], 'passed')
        self.assertEqual(report['semantic_review']['status'], 'required')
        self.assertIn('not a fidelity pass', report['semantic_review']['note'])

    def test_hedges_are_not_style_errors(self):
        for text in ['请求可能已经失败，也许需要核对状态。', 'The request might have failed; it may need review.']:
            report = check(text, text)
            self.assertEqual(report['findings'], [])

    def test_long_precise_sentence_is_advisory_only(self):
        text = ('Only administrators who have confirmed that the replacement copy is readable '
                'and that all required attachments are present may delete the old copy after the audit completes.')
        report = check(text, text)
        self.assertIn('en-long-sentence', rules(report))
        self.assertEqual(report['counts']['error'], 0)

    def test_chinese_attention_threshold_can_be_disabled(self):
        text = '服务继续处理这些有效的请求' * 10 + '。'
        report = check(text, settings=options(language='zh', zh_attention=50))
        self.assertIn('zh-long-sentence', rules(report))
        self.assertEqual(report['counts']['error'], 0)
        report = check(text, settings=options(language='zh', skip=['zh-long-sentence']))
        self.assertNotIn('zh-long-sentence', rules(report))

    def test_existing_spelling_is_preserved_without_global_normalization(self):
        text = 'The organiser checks the colour.'
        self.assertEqual(check(text, text)['findings'], [])
        changed = check('The organizer checks the color.', text)
        self.assertIn('spelling-variant', rules(changed))
        self.assertTrue(all(f['severity'] == 'advisory' for f in changed['findings']))
        self.assertNotIn('spelling-variant', rules(check('Color and colour.', 'Color and colour.')))

    def test_exact_literal_is_checked_even_inside_code(self):
        source = 'Run `deploy --dry-run`.'
        report = check('Run `deploy --force`.', source, protected=['deploy --dry-run'])
        self.assertEqual(report['status'], 'blocked')
        self.assertIn('protected-literal', rules(report))
        self.assertNotIn('protected-literal', rules(check(source, source, protected=['deploy --dry-run'])))
        with self.assertRaises(ValueError):
            check(source, source, protected=['not in source'])

    def test_protected_literals_do_not_match_inside_larger_identifiers(self):
        for literal, source, output in [('Ready','Label: Ready.','Label: NotReady.'),
                                        ('apply --safe','Run `apply --safe`.','Run `apply --safe-mode`.')]:
            with self.subTest(literal=literal):
                self.assertIn('protected-literal', rules(check(output, source, protected=[literal])))

    def test_missing_source_is_not_a_source_based_review(self):
        self.assertEqual(check('Short text.')['semantic_review']['status'], 'not_checked')
        with self.assertRaises(ValueError):
            check('Short text.', '')

    def test_empty_output_is_mandatory_error(self):
        self.assertEqual(check(' \n\t')['status'], 'blocked')
        with self.assertRaises(ValueError):
            options(skip=['empty-output'])
        with self.assertRaises(ValueError):
            options(skip=['made-up-rule'])
        with self.assertRaises(ValueError):
            options(zh_attention=0)

    def test_directness_and_noun_stack_are_optional_advice(self):
        for text, expected in [
            ('从整体角度来看，系统会进行检查。', {'zh-padding','zh-indirect-action'}),
            ('From an overall perspective, perform an analysis of the request queue memory allocation policy.',
             {'en-padding','en-indirect-action','en-noun-stack'}),
        ]:
            report = check(text)
            self.assertTrue(expected <= rules(report))
            self.assertEqual(report['counts']['error'], 0)

    def test_repeated_sentences_are_advice_not_deletion_commands(self):
        report = check('Keep the backup until verification. Keep the backup until verification.')
        self.assertIn('repeated-sentence', rules(report))
        self.assertEqual(report['counts']['error'], 0)


class MarkdownChecks(unittest.TestCase):
    def test_nonprose_does_not_trigger_style(self):
        text = ('---\nname: from an overall perspective\n---\n'
                '```text\n从整体角度来看，进行检查。\n```\n'
                '~~~\nFrom an overall perspective, perform an analysis.\n~~~\n'
                '> 从整体角度来看，进行检查。\n'
                '    From an overall perspective, perform an analysis.\n'
                '`从整体角度来看` and ``perform an `analysis` from an overall perspective``.\n'
                '<!-- From an overall perspective, perform an analysis. -->\n'
                '[Open](https://example.com/from-an-overall-perspective/12) /tmp/request_20.md\n')
        self.assertEqual(check(text)['findings'], [])

    def test_link_text_is_checked_but_destinations_are_not(self):
        text = '[从整体角度来看](https://example.com/a_(b))'
        report = check(text)
        self.assertIn('zh-padding', rules(report))
        item = report['findings'][0]['evidence'][0]
        self.assertEqual(item['text'], '从整体角度来看')
        self.assertEqual(item['column'], 2)

    def test_code_fences_close_only_with_matching_marker(self):
        text = '~~~~\n```\n从整体角度来看\n~~~\n进行检查\n~~~~\n正常文字。'
        self.assertEqual(check(text)['findings'], [])

    def test_mask_preserves_offsets_and_newlines(self):
        text = '标题\n`run --x` [label](url)\n> quote\n尾部'
        view = mask_prose(text)
        self.assertEqual(len(view), len(text))
        self.assertEqual([i for i,c in enumerate(view) if c == '\n'],
                         [i for i,c in enumerate(text) if c == '\n'])

    def test_list_markers_and_code_versions_are_not_quantity_changes(self):
        source = '1. Wait 3 seconds.\n2. Run `api_v9`.\n'
        output = '4. Wait 3 seconds.\n7. Run `api_v9`.\n'
        self.assertNotIn('number-change', rules(check(output, source)))

    def test_soft_wraps_do_not_hide_long_sentences(self):
        text = ' '.join(['word'] * 15) + '\n' + ' '.join(['word'] * 15) + '.'
        self.assertIn('en-long-sentence', rules(check(text)))
        text = '- ' + ' '.join(['word'] * 15) + '\n- ' + ' '.join(['term'] * 15)
        self.assertNotIn('en-long-sentence', rules(check(text)))

    def test_decimals_initials_and_abbreviations_stay_inside_sentences(self):
        text = 'Dr. A. Smith uses e.g. a 2.5 second timeout. Then retry.'
        pieces = list(sentences(mask_prose(text), text))
        self.assertEqual(len(pieces), 2)
        self.assertEqual(text[pieces[0][0]:pieces[0][1]], 'Dr. A. Smith uses e.g. a 2.5 second timeout.')

    def test_table_prose_has_original_locations(self):
        text = '| Topic | Description |\n| --- | --- |\n| Work | 从整体角度来看，进行检查。 |'
        report = check(text)
        self.assertIn('zh-padding', rules(report))
        self.assertTrue(all(e['line'] == 3 for f in report['findings'] for e in f['evidence']))


class BatchChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.cases = load_json(ROOT / 'evals/cases.json')
        self.case_file = self.root / 'cases.json'
        self.save_cases()
        self.outputs = self.root / 'outputs'
        self.outputs.mkdir()
        for path in (ROOT / 'evals/fixtures/accepted').glob('*.md'):
            (self.outputs / path.name).write_bytes(path.read_bytes())

    def save_cases(self):
        self.case_file.write_text(json.dumps(self.cases, ensure_ascii=False), encoding='utf-8')

    def run_batch(self):
        return check_batch.run(self.case_file, self.outputs, options())

    def test_twelve_editorial_fixtures_are_not_model_passes(self):
        report = self.run_batch()
        self.assertEqual(report['status'], 'checks_completed')
        self.assertEqual(report['summary']['checked'], 12)
        self.assertEqual(report['summary']['semantic_reviews_pending'], 12)
        for case in report['cases']:
            self.assertEqual(case['report']['findings'], [], case['id'])
            self.assertTrue(case['report']['semantic_review']['criteria'])
            self.assertTrue(all(x['status'] == 'pending' for x in case['report']['semantic_review']['criteria']))

    def test_mutations_exercise_detector_and_known_semantic_gap(self):
        report = check_batch.run(self.case_file, ROOT / 'evals/fixtures/mutated', options())
        expected = load_json(ROOT / 'evals/fixture_expectations.json')
        self.assertEqual(report['status'], 'blocked')
        for case in report['cases']:
            actual = case['report']
            self.assertTrue(set(expected[case['id']]['mutated_required_rules']) <= rules(actual), case['id'])
            errors = {f['rule'] for f in actual['findings'] if f['severity'] == 'error'}
            self.assertEqual(errors, set(expected[case['id']]['mutated_error_rules']), case['id'])
        gap = next(c['report'] for c in report['cases'] if c['id'] == 'zh-06')
        self.assertEqual(gap['semantic_review']['status'], 'required')
        self.assertTrue(gap['semantic_review']['criteria'])

    def test_missing_output_is_incomplete(self):
        (self.outputs / 'en-01.md').unlink()
        report = self.run_batch()
        self.assertEqual(report['status'], 'incomplete')
        self.assertEqual(report['summary']['checked'], 11)
        self.assertEqual(report['summary']['execution_errors'], 1)

    def test_empty_output_is_blocked(self):
        (self.outputs / 'en-01.md').write_text('')
        report = self.run_batch()
        self.assertEqual(report['status'], 'blocked')
        self.assertEqual(report['summary']['blocked'], 1)

    def test_invalid_utf8_and_symlink_are_not_skipped(self):
        (self.outputs / 'en-01.md').write_bytes(b'\xff')
        target = self.outputs / 'zh-01.md'
        target.unlink()
        target.symlink_to(ROOT / 'README.md')
        report = self.run_batch()
        self.assertEqual(report['summary']['execution_errors'], 2)
        self.assertEqual(report['status'], 'incomplete')

    def test_invalid_catalog_fails_before_any_case(self):
        for mutate in [lambda c:c['cases'].clear(),
                       lambda c:c['cases'].append(c['cases'][0]),
                       lambda c:c['cases'][0].update(id='../escape'),
                       lambda c:c['cases'][0].update(source=''),
                       lambda c:c['cases'][0].update(required=[]),
                       lambda c:c['cases'][0].update(typo='ignored?')]:
            with self.subTest(mutate=mutate):
                self.cases = load_json(ROOT / 'evals/cases.json')
                mutate(self.cases)
                self.save_cases()
                with self.assertRaises(ValueError):
                    self.run_batch()

    def test_criteria_need_source_evidence_and_cannot_overlap_optional(self):
        case = copy.deepcopy(self.cases['cases'][0])
        case['required'][0]['source_quote'] = 'fabricated'
        with self.assertRaises(ValueError):
            validate_case(case)
        case = copy.deepcopy(self.cases['cases'][0])
        case['optional'].append(copy.deepcopy(case['required'][0]))
        with self.assertRaises(ValueError):
            validate_case(case)

    def test_duplicate_json_keys_are_rejected(self):
        self.case_file.write_text('{"cases":[],"cases":[],"schema_version":1}')
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            self.run_batch()

    def test_optional_passage_cannot_contain_a_protected_literal(self):
        case = copy.deepcopy(self.cases['cases'][0])
        case['protected_literals'] = ['3种颜色']
        with self.assertRaises(ValueError):
            validate_case(case)

    def test_comparison_lists_introduced_and_resolved_findings(self):
        before = self.run_batch()
        mutated = check_batch.run(self.case_file, ROOT / 'evals/fixtures/mutated', options())
        changes = check_batch.compare(mutated, before)
        en5 = next(x for x in changes if x['id'] == 'en-05')
        self.assertIn('protected-literal', [x['rule'] for x in en5['introduced']])
        reverse = check_batch.compare(before, mutated)
        en5 = next(x for x in reverse if x['id'] == 'en-05')
        self.assertIn('protected-literal', [x['rule'] for x in en5['resolved']])

    def test_incompatible_or_malformed_baselines_are_rejected(self):
        current = self.run_batch()
        for mutate in [lambda r:r.update(checker_version='other'),
                       lambda r:r['cases'].pop(),
                       lambda r:r['cases'][0].update(context_sha256='other'),
                       lambda r:r['settings'].update(skip_rules=['number-change']),
                       lambda r:r['cases'][0]['report'].update(findings='not a list'),
                       lambda r:r['cases'][0].pop('report'),
                       lambda r:r['cases'][0].update(output_sha256='other')]:
            with self.subTest(mutate=mutate):
                old = copy.deepcopy(current)
                mutate(old)
                with self.assertRaises(ValueError):
                    check_batch.compare(current, old)

    def test_baseline_evidence_must_match_raw_text(self):
        mutated = check_batch.run(self.case_file, ROOT / 'evals/fixtures/mutated', options())
        old = copy.deepcopy(mutated)
        first = next(f for c in old['cases'] for f in c['report']['findings'] if f['evidence'])
        first['evidence'][0]['text'] = 'fabricated'
        with self.assertRaises(ValueError):
            check_batch.compare(mutated, old)


class CommandChecks(unittest.TestCase):
    def command(self, script, *args):
        return subprocess.run([sys.executable, '-B', str(ROOT/'scripts'/script), *map(str,args)],
                              capture_output=True, text=True, cwd=tempfile.gettempdir())

    def test_single_file_cli_json_and_exit_codes(self):
        good = ROOT / 'evals/fixtures/accepted/en-04.md'
        result = self.command('check_text.py', good, '--format', 'json')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)['semantic_review']['status'], 'not_checked')
        result = self.command('check_text.py', '/missing/ste-output.md', '--format', 'json')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(json.loads(result.stdout)['status'], 'not_checked')
        with tempfile.TemporaryDirectory() as temp:
            empty = Path(temp)/'empty.md'
            empty.write_text('')
            result = self.command('check_text.py', empty, '--format', 'json')
            self.assertEqual(result.returncode, 1)

    def test_batch_cli_can_run_outside_repository_and_compare(self):
        with tempfile.TemporaryDirectory() as temp:
            result = self.command('check_batch.py', '--outputs', ROOT/'evals/fixtures/accepted', '--format', 'json')
            self.assertEqual(result.returncode, 0, result.stderr)
            previous = Path(temp)/'previous.json'
            previous.write_text(result.stdout)
            result = self.command('check_batch.py', '--outputs', ROOT/'evals/fixtures/mutated', '--baseline', previous, '--format', 'json')
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertEqual(len(json.loads(result.stdout)['comparison']), 12)

    def test_unknown_options_and_bad_threshold_stop_execution(self):
        for args in [('--skip-rule','made-up'), ('--skip-rule','empty-output'), ('--zh-attention','0'), ('--langauge','en')]:
            result = self.command('check_text.py', ROOT/'evals/fixtures/accepted/en-04.md', *args)
            self.assertEqual(result.returncode, 2)


if __name__ == '__main__':
    unittest.main()
