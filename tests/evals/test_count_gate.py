"""Count acceptance is not inferred from provider success or cached readings."""

import support  # noqa: F401

import unittest

from evals.helpers import RunTestCase, put
from lib.evals.count_gate import check_counts
from lib.evals import runtime as evals_runtime
from lib.evals import records as evals_records
from lib.evals import report as evals_report


class CountGateTests(RunTestCase):
    def test_empty_required_field_fails_despite_nonempty_response(self):
        self.configure([{'scope': 'whole', 'max': 20},
                        {'scope': 'between', 'start': '<A>', 'end': '</A>',
                         'min': 2, 'max': 5}])
        for text, passed in (('<A> </A> Explanation.', False),
                             ('<A>One</A> Explanation.', False),
                             ('<A>One two</A> Explanation.', True)):
            with self.subTest(text=text):
                self.save_response(response=text)
                result = check_counts(self.out, ['sopa'])
                self.assertEqual(result['passed'], passed)
                self.assertEqual(result['rows'][0]['checks'][0]['status'], 'pass')
                counts = evals_report.summarize(self.out)['deterministic_counts']['sopa']
                self.assertEqual(counts['overshoot_words_or_chars'], [])
                deficit = result['rows'][0]['checks'][1]['under_by']
                self.assertEqual(counts['undershoot_words_or_chars'], [deficit] if deficit else [])

    def configure(self, checks):
        self.case['case']['count_checks'] = checks
        self.out = self.tmp / 'counts'
        self.out.mkdir()
        self.manifest = evals_runtime.snapshot_run(self.out, [self.case], self.args, self.staged)

    def save_response(self, **changes):
        record = self.subject('sopa', runtime_sha256=self.manifest['runtime_sha256'], **changes)
        put(self.out, 'responses/sopa', record)
        return record

    def test_count_overrun_fails_even_with_success_and_forged_cached_pass(self):
        self.configure([{'scope': 'whole', 'max': 2}])
        record = self.save_response(response='one two three',
            count_checks=[{'status': 'pass', 'count': 1}])
        result = check_counts(self.out, ['sopa'])
        self.assertFalse(result['passed'])
        self.assertEqual(result['rows'][0]['status'], 'fail')
        self.assertEqual(result['rows'][0]['checks'][0]['count'], 3)
        path = self.out / 'responses/sopa' / evals_records.record_name(record['key'])
        self.assertEqual(evals_records.read_record(path), record)
        self.assertFalse(record['is_error'])

    def test_exact_boundary_passes_only_for_explicitly_selected_condition(self):
        self.configure([{'scope': 'whole', 'max': 2}])
        self.save_response(response='one two')
        self.assertTrue(check_counts(self.out, ['sopa'])['passed'])
        result = check_counts(self.out)
        self.assertFalse(result['passed'])
        self.assertEqual([r['status'] for r in result['rows']], ['pass', 'not_run'])

    def test_missing_ambiguous_field_cannot_be_ignored_when_whole_limit_passes(self):
        self.configure([{'scope': 'whole', 'max': 20},
                        {'scope': 'between', 'start': '<A>', 'end': '</A>', 'max': 5}])
        self.save_response(response='No field markers')
        result = check_counts(self.out, ['sopa'])
        self.assertFalse(result['passed'])
        self.assertEqual(result['rows'][0]['status'], 'unverified')
        self.assertEqual([c['status'] for c in result['rows'][0]['checks']], ['pass', 'unverified'])

    def test_unconfigured_or_failed_provider_response_is_not_count_acceptance(self):
        self.save_response()
        result = check_counts(self.out, ['sopa'])
        self.assertFalse(result['passed'])
        self.assertEqual(result['rows'][0]['status'], 'unconfigured')
        record = self.save_response()
        record['is_error'] = True
        put(self.out, 'responses/sopa', record)
        self.assertEqual(check_counts(self.out, ['sopa'])['rows'][0]['status'], 'subject_error')

    def test_incompatible_response_and_unknown_selection_fail_closed(self):
        self.configure([{'scope': 'whole', 'max': 2}])
        self.save_response(model='different-model')
        result = check_counts(self.out, ['sopa'])
        self.assertFalse(result['passed'])
        self.assertEqual(result['rows'][0]['status'], 'provenance_error')
        with self.assertRaisesRegex(ValueError, 'Unknown cases'):
            check_counts(self.out, ['sopa'], ['unknown:case'])
        for conditions in ([], ['unknown']):
            with self.assertRaises(ValueError):
                check_counts(self.out, conditions)

    def test_no_cases_does_not_vacuously_pass(self):
        self.out = self.tmp / 'empty'
        self.out.mkdir()
        evals_runtime.snapshot_run(self.out, [], self.args, self.staged)
        result = check_counts(self.out, ['sopa'])
        self.assertFalse(result['passed'])
        self.assertEqual(result['rows'], [])


if __name__ == '__main__':
    unittest.main()
