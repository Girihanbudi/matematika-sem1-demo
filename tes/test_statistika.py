import unittest

from kode.statistika import median, rata_rata


class TesRataRata(unittest.TestCase):
    def test_tiga_angka(self):
        self.assertEqual(rata_rata([2, 4, 6]), 4)

    def test_lima_angka(self):
        self.assertEqual(rata_rata([70, 80, 75, 90, 85]), 80)


class TesMedian(unittest.TestCase):
    def test_banyak_data_ganjil(self):
        self.assertEqual(median([3, 1, 2]), 2)

    def test_banyak_data_genap(self):
        self.assertEqual(median([4, 1, 3, 2]), 2.5)
