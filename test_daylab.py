import unittest
import daylab as lab


class DayLabTests(unittest.TestCase):
    def test_default(self):
        t = lab.compare(lab.DEFAULT)['totals']
        self.assertAlmostEqual(t['default_wh'], 349.31)
        self.assertAlmostEqual(t['default_g_co2e'], 14.461434)

    def test_video(self):
        self.assertAlmostEqual(lab.rates()['video_generation'][1], 504.217925)

    def test_grid(self):
        self.assertGreater(lab.compare(lab.DEFAULT, 'Poland')['totals']['default_g_co2e'], 200)

    def test_bad_input(self):
        for bad in ({'chat_short': -1}, {'unknown': 1}, {'chat_short': 0.5}):
            with self.assertRaises(ValueError):
                lab.compare(bad)

    def test_zero(self):
        self.assertEqual(lab.compare({'chat_short': 0})['totals']['default_wh'], 0)
