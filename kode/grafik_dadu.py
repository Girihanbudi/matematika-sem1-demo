"""Gambar hasil simulasi dadu sebagai file SVG."""

import sys

from kode.dadu import lempar

SKALA = 900  # tinggi batang (piksel) untuk frekuensi 1
DASAR = 230  # posisi garis bawah


def buat_svg(banyak=600):
    """Kembalikan grafik batang frekuensi relatif sebagai teks SVG."""
    bagian = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 290" '
        'font-family="sans-serif" font-size="13">',
        '<rect width="440" height="290" fill="white"/>',
    ]
    for i, f in enumerate(lempar(banyak)):
        x, tinggi = 40 + i * 62, f * SKALA
        bagian.append(
            f'<rect x="{x}" y="{DASAR - tinggi:.1f}" width="44" '
            f'height="{tinggi:.1f}" fill="#2f6fb0"/>'
        )
        bagian.append(
            f'<text x="{x + 22}" y="{DASAR - tinggi - 8:.1f}" '
            f'text-anchor="middle">{f:.3f}</text>'
        )
        bagian.append(
            f'<text x="{x + 22}" y="{DASAR + 20}" text-anchor="middle">{i + 1}</text>'
        )
    y = DASAR - SKALA / 6
    bagian.append(
        f'<line x1="30" x2="410" y1="{y:.1f}" y2="{y:.1f}" '
        'stroke="#c0392b" stroke-width="2" stroke-dasharray="6 4"/>'
    )
    bagian.append(
        '<text x="220" y="24" text-anchor="middle" fill="#c0392b">'
        "Garis putus-putus: peluang teoretis 1/6</text>"
    )
    bagian.append(
        f'<text x="220" y="{DASAR + 45}" text-anchor="middle">'
        f"Sisi dadu ({banyak} lemparan)</text>"
    )
    bagian.append("</svg>")
    return "\n".join(bagian) + "\n"


if __name__ == "__main__":
    with open(sys.argv[1], "w", encoding="utf-8") as berkas:
        berkas.write(buat_svg())
