# LIS Tree: Largest Monotonically Increasing Subsequence

**Praktikum 1 Teori Graf, Kelompok C14**

Demo online: **https://tegrafc14.pythonanywhere.com/**

> Aplikasi ini di-hosting menggunakan **PythonAnywhere** beginner account dan aktif sampai **14 Desember 2027**. Setelah tanggal tersebut link demo dapat kedaluwarsa. Aplikasi tetap bisa dijalankan secara lokal.

Aplikasi web untuk mencari *Largest Monotonically Increasing Subsequence* (LIS) dari sebuah deret bilangan menggunakan **tree**, lengkap dengan visualisasi interaktif dan animasi pembentukan tree.

Soal praktikum: deret `4, 1, 13, 7, 0, 2, 8, 11, 3`

## Cara menjalankan aplikasi

### Opsi 1: Lewat link online (tanpa instalasi)

1. Buka **https://tegrafc14.pythonanywhere.com/** di browser.

2. Aplikasi langsung bisa dipakai, tanpa instal apa pun.

### Opsi 2: Dijalankan secara lokal di komputer sendiri

**Prasyarat:** Python 3.9 atau lebih baru, dan `pip`.

1. Lakukan git clone, lalu buka terminal di folder `sourcecode`.
2. Instal dependensi:
   ```bash
   pip install -r requirements.txt
   ```
   
3. Jalankan aplikasi:
   ```bash
   python app.py
   ```
   
4. Buka **http://127.0.0.1:5000** di browser.
5. Untuk menghentikan aplikasi, tekan `Ctrl + C` di terminal.

> Jangan membuka `templates/index.html` langsung dengan klik dua kali. Halaman membutuhkan server Python agar tombol berfungsi.

### Cara mengoperasikan aplikasi

1. Masukkan deret bilangan (dipisah koma) pada kolom input, atau klik **Soal praktikum** / **Acak** untuk mengisinya.
2. (Opsional) Hilangkan centang **naik tegas** jika nilai yang sama boleh dihitung sebagai naik.
3. Klik **Bangun tree**. Tree dibentuk dengan animasi, dan statistik muncul di panel kiri.
4. Gunakan **Putar animasi** / **Jeda** atau slider untuk mengatur langkah pembentukan tree.
5. Pilih salah satu LIS pada bagian **Highlight LIS** untuk menandai jalurnya. Klik lagi atau tekan **Matikan highlight** untuk mematikannya.
6. Arahkan kursor ke sebuah node untuk melihat subsequence dari root sampai node tersebut.

> Setiap kali input atau opsi berubah, klik **Bangun tree** lagi untuk memperbarui tree.

---

## Dokumentasi aplikasi

![image alt](https://github.com/HmizR/tegraf-c14-praktikum/blob/77be5cdaaee7114b03895eb19a161fcf6422ccaf/praktikum-1/images/Cuplikan%20layar%202026-12-14%20205456.png)

---

## Hasil untuk soal praktikum

| Keterangan | Nilai |
|---|---|
| Panjang LIS | 4 |
| Jumlah LIS | 4 |
| Jumlah node pada tree | 48 |

Keempat LIS tersebut:

- `4 → 7 → 8 → 11`
- `1 → 7 → 8 → 11`
- `1 → 2 → 8 → 11`
- `0 → 2 → 8 → 11`

---

## Cara kerja tree

1. **Root** adalah node virtual. Anak-anak root adalah setiap elemen deret sebagai titik awal subsequence.
2. **Anak dari sebuah node** (elemen ke-*i*) adalah semua elemen ke-*j* dengan *j > i* yang nilainya lebih besar dari elemen ke-*i*.
3. Setiap jalur dari root ke sebuah node merupakan satu subsequence yang naik.
4. **LIS** adalah jalur terpanjang dari root. Jika ada beberapa jalur dengan panjang sama, semuanya ditampilkan.

Tree dibangun secara rekursif (DFS), dan ID node mengikuti urutan pembentukannya. Urutan itulah yang dipakai untuk animasi.

---

## Batasan

- Maksimal **15 bilangan** per input, dan maksimal **6000 node** pada tree.
- Jumlah node tree bisa tumbuh sangat cepat (hingga eksponensial) seiring panjang deret, sehingga batas ini dipasang agar tampilan tetap terbaca.
- Durasi animasi sebanding dengan jumlah node (sekitar 0,38 detik per node).

---
