"""Regression tests for accepting referee results, not bot-reported scores."""
import copy
import unittest

from bench import result_record


class VerdictTests(unittest.TestCase):
    def setUp(self):
        self.raw = dict(metadata='{"points":"123.0"}', scores={'0': 1},
                        summaries=['', 'Congratulations! Your final score is 123'],
                        outputs={'0': [None] + ['WAIT\n', '', ''] * 20})

    def test_animation_frames_are_not_turns(self):
        verdict = result_record(self.raw)
        self.assertTrue(verdict['valid'])
        self.assertEqual(verdict['turns'], 20)
        self.assertEqual(verdict['points'], 123)

    def test_partial_score_after_timeout_is_ineligible(self):
        self.raw['summaries'][-1] = 'Your code timed out, but the score before timeout is still counted. Your final score is 123'
        verdict = result_record(self.raw)
        self.assertFalse(verdict['valid'])
        self.assertTrue(verdict['timeout'])

    def test_ignored_actions_are_ineligible(self):
        self.raw['summaries'].insert(0, 'Warning: could not create tube, not enough resources.')
        self.assertFalse(result_record(self.raw)['valid'])

    def test_early_exit_is_ineligible(self):
        self.raw['outputs']['0'] = ['WAIT\n'] * 19
        self.assertFalse(result_record(self.raw)['valid'])

    def test_zero_is_completed_but_not_a_win(self):
        self.raw.update(metadata='{"points":"0.0"}', scores={'0': 0},
                        summaries=['Your solution did not score any points.'])
        verdict = result_record(self.raw)
        self.assertTrue(verdict['valid'])
        self.assertFalse(verdict['game_won'])

    def test_nonfinite_is_rejected(self):
        for value in ['NaN', 'Infinity', '-1']:
            raw = copy.deepcopy(self.raw)
            raw['metadata'] = '{"points":"' + value + '"}'
            with self.assertRaises(ValueError):
                result_record(raw)


if __name__ == '__main__':
    unittest.main()
