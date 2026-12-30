import unittest
from subshift import shift

CUE = "1\r\n00:00:01,000 --> 00:00:02,000 X1:20\r\n早安\r\nHello"


class ShiftTests(unittest.TestCase):
    def test_round_trip(self):
        text = "\ufeff" + CUE + "\r\n\r\n" + CUE
        self.assertEqual(shift(shift(text, 3600123), -3600123), text)

    def test_clip(self):
        self.assertIn("00:00:00,000 --> 00:00:00,500", shift(CUE, -1500))

    def test_drop(self):
        self.assertEqual(shift(CUE + "\n\n" + shift(CUE, 2000), -2000), CUE)

    def test_bad_input(self):
        for text in ("", "bad", CUE.replace("01,000", "03,000")):
            with self.assertRaises(ValueError):
                shift(text, 0)

    def test_empty_output(self):
        with self.assertRaises(ValueError):
            shift(CUE, -2000)
