# Case-Based Searching: Genetic Algorithm (Searching.py)

Proyek ini mengimplementasikan **Algoritma Genetika (GA)** untuk menyelesaikan masalah optimasi numerik. [cite_start]Program dirancang untuk mencari nilai $x_1$ dan $x_2$ yang menghasilkan nilai minimum pada fungsi matematis tertentu tanpa menggunakan library eksternal GA[cite: 7, 24, 50].

## 📋 Deskripsi Masalah
Meminimalkan fungsi berikut:
$$f(x_{1},x_{2})=-(sin(x_{1})cos(x_{2})tan(x_{1}+x_{2})+\frac{1}{2}exp(1-\sqrt{x_{2}}^{2}))$$
[cite_start]Dengan batasan domain[cite: 4, 6]:
* $-10 \le x_1 \le 10$
* $-10 \le x_2 \le 10$

## ⚙️ Komponen Algoritma
[cite_start]Program ini mengimplementasikan 7 proses utama GA secara manual [cite: 17-23]:
1. **Inisialisasi Populasi**: Membangun individu biner secara acak.
2. **Dekode Kromosom**: Mengonversi bit biner menjadi nilai riil dalam rentang $[-10, 10]$.
3. **Perhitungan Fitness**: Evaluasi individu berdasarkan fungsi objektif.
4. **Pemilihan Orangtua**: Menggunakan *Roulette Wheel Selection*.
5. **Crossover**: *Single-point crossover* untuk pertukaran genetik.
6. **Mutasi**: *Bit-flip mutation* untuk menjaga variasi populasi.
7. **Pergantian Generasi**: Strategi *Elitism* untuk mempertahankan individu terbaik.

## 🚀 Cara Menjalankan
1. Pastikan Python 3.x telah terinstal.
2. Jalankan script utama:
   ```bash
   python Searching.py