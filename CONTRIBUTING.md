# Panduan kontribusi

1. Cari atau buat **issue** yang menjelaskan pekerjaannya.
2. Buat **branch** dari `main`. Tidak punya akses tulis? Buat **fork** dulu.
3. Edit, lalu simpan sebagai commit kecil dengan pesan yang jelas.
4. Buka **pull request** ke `main`. Tulis `Closes #nomor-issue` agar issue tertutup otomatis setelah merge.
5. Tunggu tes hijau, minta teman me-review, lalu **merge**.

Kritik hasilnya, bukan orangnya. Jangan commit password, token, `.env`, atau data pribadi.

## Pesan commit

Repository ini memakai bahasa Inggris dan format [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):

```
jenis(bagian): deskripsi singkat
```

Contoh: `fix(statistika): divide mean by n instead of 3`. Bagian dalam kurung boleh dikosongkan.

| Jenis | Dipakai untuk |
| --- | --- |
| `feat` | Fitur baru |
| `fix` | Perbaikan kesalahan |
| `docs` | Catatan dan dokumentasi |
| `refactor` | Perubahan kode tanpa fitur baru atau perbaikan |
| `ci` | Workflow otomatis |
| `chore` | Pekerjaan pendukung lain |
| `revert` | Pembatalan commit |

Judul PR memakai format yang sama.
