# Visualisasi Knight's Tour

Aplikasi desktop untuk mencari dan memvisualisasikan Open Tour dan Closed Tour pada papan catur 8×8. Aplikasi ini dibuat menggunakan Python dan Tkinter.

## Persyaratan

- Python 3.10 atau lebih baru
- Tkinter, biasanya sudah disertakan dalam instalasi standar Python

Aplikasi ini tidak memerlukan paket pihak ketiga.

## Menjalankan aplikasi

Dari direktori `praktikum-2`, jalankan:

```bash
cd src
python main.py
```

Di Windows, gunakan `py main.py` sebagai pengganti `python main.py` jika Python Launcher tersedia.

## Menggunakan visualisasi

1. Klik petak untuk memilih posisi awal kuda. Koordinat internal papan menggunakan format `(row, col)` dengan indeks mulai dari nol. Petak kiri atas adalah `(0, 0)` dan diberi label A8 pada GUI.
2. Pilih **Open Tour** atau **Closed Tour**.
3. Klik **Generate Tour** dan tunggu hasil pencarian. Pencarian berjalan di thread terpisah agar jendela tetap responsif.
4. Periksa rute bernomor. Gunakan **Previous**, **Next**, **Play**, **Pause**, dan **Reset** untuk menelusuri rute.

Bagian hasil menampilkan status pencarian, petak awal, waktu eksekusi, jumlah node yang dikunjungi, dan jumlah backtrack. Rute divalidasi sebelum ditampilkan sebagai solusi yang berhasil.

## Open Tour dan Closed Tour

- **Open Tour:** kuda mengunjungi setiap petak tepat satu kali. Petak terakhir tidak harus terhubung ke petak awal.
- **Closed Tour:** kuda mengunjungi setiap petak tepat satu kali, dan petak terakhir dapat dicapai dari petak awal dengan satu langkah kuda sehingga membentuk siklus.

## Cara kerja solver

Solver menggunakan backtracking rekursif. Pada setiap langkah, solver mengurutkan petak tujuan yang legal dan belum dikunjungi berdasarkan jumlah langkah lanjutan yang tersedia. Petak dengan pilihan lanjutan lebih sedikit dicoba lebih dulu, mengikuti heuristik Warnsdorff. Jika rute parsial tidak dapat diselesaikan, solver melakukan backtrack dan mencoba kandidat lain.

Pencarian Closed Tour juga memeriksa apakah langkah terakhir dapat kembali ke petak awal. Solver mencoba beberapa urutan tie-break yang deterministik dengan batas pencarian. Jika batas tercapai, hasilnya menyatakan bahwa pencarian belum menemukan rute; hasil tersebut bukan bukti bahwa solusi tidak ada.

Aturan papan dan validasi rute berada di `src/core/board.py`. Solver dan struktur data `SolveResult` berada di `src/algorithms/solver.py`. Antarmuka Tkinter berada di `src/visualization/gui.py`.

## Menjalankan pengujian

Dari direktori `praktikum-2`, jalankan:

```bash
python -m unittest discover -s src/tests -t src -v
```

## Screenshot

![app](./assets/app.png)