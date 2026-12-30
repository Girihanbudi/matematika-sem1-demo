import unittest

from kode.statistika import rata_rata


class TesRataRata(unittest.TestCase):
    def test_tiga_angka(self):
        self.assertEqual(rata_rata([2, 4, 6]), 4)

    def test_lima_angka(self):
        self.assertEqual(rata_rata([70, 80, 75, 90, 85]), 80)
