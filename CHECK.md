# CHECK — tes lokal gaya grader

Metode: entry disalin ke folder temp, semua file di-chmod 0444 dan folder
0555 (read-only), lalu `main.py` dijalankan sebagai user `nobody` dari
cwd `/` sebanyak dua kali dengan `MAKEFUN_OUTPUT_DIR` menunjuk folder temp
writable yang sama. Folder temp dibersihkan setelah tes.

Hasil:

- Run 1: exit 0.
- Run 2: exit 0.
- `entry.txt` kedua run byte-identical (`cmp` bersih).
- Isi `entry.txt`:
  `★☆☆☆☆ I am the Chosen One, yet he hoards 99 potions 'for later' while I die to a tutorial slime. Apparently 'later' is my funeral. Would not be controlled again.`
- Panjang line: 161 karakter (162 termasuk newline penutup; batas gate 199).
- Ukuran file: 172 byte (bintang Unicode multi-byte).
- Mode file hasil: 644.
- Satu baris, UTF-8, bukan hanya whitespace — lolos gate 1–199 karakter.
