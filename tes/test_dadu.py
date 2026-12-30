import unittest

from kode.dadu import lempar


class TesDadu(unittest.TestCase):
    def test_total_frekuensi_satu(self):
        self.assertAlmostEqual(sum(lempar(600)), 1)

    def test_mendekati_seperenam(self):
        for frekuensi in lempar(60000):
            self.assertAlmostEqual(frekuensi, 1 / 6, delta=0.01)
