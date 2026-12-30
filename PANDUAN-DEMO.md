# Panduan demo

Contoh untuk setiap topik di slide *Git & GitHub*. Buka tautannya saat slide terkait tampil.

## Konsep Git

| Slide | Topik | Contoh |
| --- | --- | --- |
| 4 | Riwayat commit | [Semua commit](https://github.com/Girihanbudi/matematika-sem1-demo/commits/main) |
| 6 | Repository dan README | [Halaman utama](https://github.com/Girihanbudi/matematika-sem1-demo) |
| 8 | Diff | [`jumlah / 3` menjadi `jumlah / n`](https://github.com/Girihanbudi/matematika-sem1-demo/commit/cd79c98) |
| 8 | Revert | [Commit keliru](https://github.com/Girihanbudi/matematika-sem1-demo/commit/5b68f9a), lalu [pembatalannya](https://github.com/Girihanbudi/matematika-sem1-demo/commit/a32f744) |
| 9 | Pesan commit dan `.gitignore` | [CONTRIBUTING.md](CONTRIBUTING.md#pesan-commit), [.gitignore](.gitignore) |
| 11 | Branch dan merge | [Network graph](https://github.com/Girihanbudi/matematika-sem1-demo/network) |
| 12 | Konflik yang sudah selesai | [PR #11](https://github.com/Girihanbudi/matematika-sem1-demo/pull/11) |

## Fitur GitHub

| Slide | Topik | Contoh |
| --- | --- | --- |
| 13 | Issues | [Daftar issue](https://github.com/Girihanbudi/matematika-sem1-demo/issues), [milestone Catatan UTS](https://github.com/Girihanbudi/matematika-sem1-demo/milestone/1) |
| 13 | Projects | [Board](https://github.com/users/Girihanbudi/projects/2/views/2) |
| 14 | PR dengan review dan perbaikan | [PR #9](https://github.com/Girihanbudi/matematika-sem1-demo/pull/9) |
| 15 | Fork dan panduan kontribusi | Tombol **Fork**, [CONTRIBUTING.md](CONTRIBUTING.md), [LICENSE](LICENSE) |
| 16 | CI | [Workflow Tes](https://github.com/Girihanbudi/matematika-sem1-demo/actions/workflows/tes.yml) |
| 16 | CD | [Workflow website](https://github.com/Girihanbudi/matematika-sem1-demo/actions/workflows/pages.yml), [workflow rilis](https://github.com/Girihanbudi/matematika-sem1-demo/actions/workflows/rilis.yml) |
| 17 | Releases | [Daftar rilis](https://github.com/Girihanbudi/matematika-sem1-demo/releases) |
| 17 | Discussions dan Wiki | [Discussions](https://github.com/Girihanbudi/matematika-sem1-demo/discussions), [Wiki](https://github.com/Girihanbudi/matematika-sem1-demo/wiki) |
| 20 | GitHub Pages | [Website](https://girihanbudi.github.io/matematika-sem1-demo/) |

## Latihan langsung

Demo 01 sampai 03 memakai repository baru bernama `matematika-sem1`. Tiga PR berikut sengaja dibiarkan terbuka di repository ini.

### 1. Merge, lalu website berubah: [PR #13](https://github.com/Girihanbudi/matematika-sem1-demo/pull/13)

1. Buka **Files changed** dan baca perubahannya.
2. Klik **Merge pull request**.
3. Buka tab **Actions** dan tunggu *Terbitkan website* selesai.
4. Muat ulang [website](https://girihanbudi.github.io/matematika-sem1-demo/). Grafik fungsi muncul dan issue #3 tertutup.

### 2. Tes merah menjadi hijau: [PR #14](https://github.com/Girihanbudi/matematika-sem1-demo/pull/14)

1. Buka tab **Checks**. Tes gagal: median 1, 2, 3, 4 seharusnya 2,5, tetapi hasilnya 3.
2. Di **Files changed**, buka menu `...` pada `kode/statistika.py`, lalu pilih **Edit file**.
3. Ganti baris terakhir fungsi `median` dengan:

   ```python
       if len(urut) % 2 == 0:
           return (urut[tengah - 1] + urut[tengah]) / 2
       return urut[tengah]
   ```

4. Commit ke branch `median` dengan pesan `fix(statistika): handle even-length data in median`.
5. Tes berjalan ulang dan menjadi hijau.

### 3. Selesaikan konflik: [PR #15](https://github.com/Girihanbudi/matematika-sem1-demo/pull/15)

1. Klik **Resolve conflicts**.
2. Sepakati satu judul bersama kelas, lalu hapus baris `<<<<<<<`, `=======`, dan `>>>>>>>`.
3. Klik **Mark as resolved**, lalu **Commit merge**.

Sisa tugas untuk mahasiswa: [issue #4](https://github.com/Girihanbudi/matematika-sem1-demo/issues/4), menambah contoh fungsi linear.
