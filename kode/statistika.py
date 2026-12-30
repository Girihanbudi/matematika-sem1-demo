"""Fungsi statistik sederhana untuk Bab 1."""


def rata_rata(data):
    """Hitung rata-rata dari daftar angka."""
    jumlah = sum(data)
    n = len(data)
    return jumlah / n


def median(data):
    """Cari nilai tengah setelah data diurutkan."""
    urut = sorted(data)
    tengah = len(urut) // 2
    return urut[tengah]
