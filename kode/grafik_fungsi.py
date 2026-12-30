"""Gambar grafik f(x) = x^2 sebagai file SVG."""

import sys


def f(x):
    return x**2


def buat_svg():
    """Kembalikan grafik f untuk x dari -3 sampai 3 sebagai teks SVG."""

    def posisi(x, y):  # ubah koordinat matematika menjadi piksel
        return 220 + x * 60, 250 - y * 24

    titik = " ".join(
        "{:.1f},{:.1f}".format(*posisi(i / 10, f(i / 10))) for i in range(-30, 31)
    )
    bagian = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 290" '
        'font-family="sans-serif" font-size="13">',
        '<rect width="440" height="290" fill="white"/>',
        '<path d="M20 250H420M220 20V270" stroke="#888"/>',
        f'<polyline points="{titik}" fill="none" stroke="#2f6fb0" stroke-width="3"/>',
    ]
    for x in range(-3, 4):
        px, py = posisi(x, f(x))
        bagian.append(f'<circle cx="{px}" cy="{py}" r="4" fill="#c0392b"/>')
        geser = 12 if x == 0 else 0
        bagian.append(f'<text x="{px + geser}" y="268" text-anchor="middle">{x}</text>')
    bagian.append('<text x="235" y="30">f(x) = x²</text>')
    bagian.append("</svg>")
    return "\n".join(bagian) + "\n"


if __name__ == "__main__":
    with open(sys.argv[1], "w", encoding="utf-8") as berkas:
        berkas.write(buat_svg())
