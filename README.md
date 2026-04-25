# Implementasi Algoritma Genetika untuk Minimasi Fungsi Matematika

Tugas ini merupakan bagian dari **Case Based Searching - Kecerdasan Buatan (RPL)** untuk mencari nilai minimum dari fungsi matematis tertentu menggunakan Algoritma Genetika (GA) tanpa bantuan library eksternal GA.

## 📋 Deskripsi Masalah
Mencari nilai $x_1$ dan $x_2$ pada rentang $-10 \le x \le 10$ yang meminimalkan fungsi:
$$f(x_{1},x_{2})=-(sin(x_{1})cos(x_{2})tan(x_{1}+x_{2})+\frac{1}{2}exp(1-\sqrt{x_{2}}^{2}))$$

## 🛠️ Analisis & Desain GA
Berikut adalah parameter dan metode yang digunakan dalam program ini:

* **Ukuran Populasi**: 50 individu.
* **Rancangan Kromosom**: Representasi Biner (40 bit). 
    * 20 bit pertama untuk $x_1$.
    * 20 bit sisanya untuk $x_2$.
* **Metode Dekode**: Konversi biner ke riil sesuai domain $[-10, 10]$.
* **Pemilihan Orangtua**: *Roulette Wheel Selection*.
* **Operasi Genetik**:
    * **Crossover**: *Single-point Crossover* dengan probabilitas $P_c = 0.8$.
    * **Mutasi**: *Bit-flip Mutation* dengan probabilitas $P_m = 0.1$.
* **Pergantian Generasi**: *Elitism* (Menyimpan individu terbaik dari generasi sebelumnya).
* **Kriteria Penghentian**: Loop evolusi maksimal 100 generasi.

## 🚀 Cara Menjalankan
Pastikan Anda sudah menginstal Python (versi 3.x direkomendasikan) pada perangkat Anda.

1. Simpan kode program ke dalam file bernama `Searching.py`.
2. Buka terminal atau command prompt.
3. Jalankan perintah berikut:
   ```bash
   python Searching.py