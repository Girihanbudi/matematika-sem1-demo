import unittest

from kode.grafik_fungsi import f


class TesFungsiKuadrat(unittest.TestCase):
    def test_nilai_fungsi(self):
        self.assertEqual([f(x) for x in (-2, -1, 0, 1, 2)], [4, 1, 0, 1, 4])
