"""Simulasi lempar dadu untuk Bab 2."""

import random


def lempar(banyak, benih=1):
    """Lempar dadu dan kembalikan frekuensi relatif sisi 1 sampai 6.

    Benih (seed) yang sama selalu memberi hasil yang sama.
    """
    acak = random.Random(benih)
    hasil = [acak.randint(1, 6) for _ in range(banyak)]
    return [hasil.count(sisi) / banyak for sisi in range(1, 7)]


if __name__ == "__main__":
    print("Peluang teoretis: 0.167")
    for banyak in (60, 600, 60000):
        frekuensi = " ".join(f"{f:.3f}" for f in lempar(banyak))
        print(f"{banyak:>6} lemparan: {frekuensi}")
