"""Regression checks for the synthetic R3 example."""
import unittest

from eval_demo import verify


class TestReport(unittest.TestCase):
    def test_corrected(self):
        self.assertEqual(verify(13, ["C1a", "S7b"]), "PASS")

    def test_wrong_source(self):
        self.assertEqual(verify(13, ["C1a", "B4b"]), "FAIL")

    def test_lost_receipt(self):
        self.assertEqual(verify(13, ["C1a", "S7b"], receipt=None), "UNKNOWN")

    def test_confirmed_absence(self):
        self.assertEqual(verify(13, ["C1a", "S7b"], receipt=False), "FAIL")

    def test_wrong_value(self):
        self.assertEqual(verify(14, ["C1a", "S7b"]), "FAIL")

    def test_error_takes_priority_over_missing_log(self):
        self.assertEqual(verify(13, ["C1a", "B4b"], receipt=None), "FAIL")

    def test_untrusted_receipt_type(self):
        with self.assertRaises(ValueError):
            verify(13, ["C1a", "S7b"], receipt="yes")


if __name__ == "__main__":
    unittest.main()
