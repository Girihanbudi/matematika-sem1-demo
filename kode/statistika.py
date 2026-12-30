"""Fungsi statistik sederhana untuk Bab 1."""


def rata_rata(data):
    """Hitung rata-rata dari daftar angka."""
    jumlah = sum(data)
    n = len(data)
    return jumlah / (n - 1)
