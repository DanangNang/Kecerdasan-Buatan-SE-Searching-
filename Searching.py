import random
import math

# --- 1. INISIALISASI POPULASI [cite: 17] ---
def inisialisasi_populasi(ukuran_pop, panjang_krom):
    return [[random.randint(0, 1) for _ in range(panjang_krom)] for _ in range(ukuran_pop)]

# --- 2. DEKODE KROMOSOM [cite: 18] ---
def decode(kromosom, low, high):
    setengah = len(kromosom) // 2
    part_x1 = kromosom[:setengah]
    part_x2 = kromosom[setengah:]
    
    def bin_to_decimal(bits, low_val, high_val):
        L = len(bits)
        desimal = sum(bit * (2**(L - 1 - i)) for i, bit in enumerate(bits))
        return low_val + desimal * (high_val - low_val) / (2**L - 1)

    x1 = bin_to_decimal(part_x1, low, high)
    x2 = bin_to_decimal(part_x2, low, high)
    return x1, x2

# --- 3. PERHITUNGAN FITNESS [cite: 19] ---
def hitung_fitness(kromosom, low, high):
    x1, x2 = decode(kromosom, low, high)
    try:
        # Fungsi: f(x1,x2) = -(sin(x1)cos(x2)tan(x1+x2) + 0.5*exp(1-sqrt(x2^2))) [cite: 4]
        f = -(math.sin(x1) * math.cos(x2) * math.tan(x1 + x2) + 0.5 * math.exp(1 - abs(x2)))
        # Fitness untuk minimasi: semakin kecil f, semakin besar fitness
        return 1 / (f + 1000), f 
    except:
        return 0, 999

# --- 4. PEMILIHAN ORANGTUA [cite: 20] ---
def pemilihan_orangtua(populasi, fitness_values):
    """
    TODO: Implementasikan metode pemilihan orangtua.
    Saran: Gunakan metode Roulette Wheel atau Tournament Selection.
    Gunakan list fitness_values untuk menentukan probabilitas pemilihan.
    """
    pass

# --- 5. CROSSOVER (PINDAH SILANG) [cite: 21] ---
def crossover(p1, p2, pc):
    """
    TODO: Implementasikan metode pindah silang (crossover).
    Gunakan parameter 'pc' (Probabilitas Crossover)[cite: 13].
    Saran: Gunakan Single-point crossover dengan menukar potongan list kromosom.
    """
    pass

# --- 6. MUTASI [cite: 22] ---
def mutasi(kromosom, pm):
    """
    TODO: Implementasikan metode mutasi genetik.
    Gunakan parameter 'pm' (Probabilitas Mutasi)[cite: 13].
    Saran: Lakukan perulangan pada setiap bit, jika random < pm, balik nilainya (0 jadi 1).
    """
    pass

# --- 7. PERGANTIAN GENERASI (Seleksi Survivor) [cite: 23] ---
def pergantian_generasi(populasi_lama, populasi_baru, fitness_lama, fitness_baru):
    """
    TODO: Implementasikan metode seleksi survivor untuk generasi berikutnya[cite: 14].
    Saran: Gunakan strategi Elitism (masukkan individu terbaik dari populasi lama ke baru).
    """
    pass

# --- FUNGSI UTAMA ---
def main():
    print(" ")
    print("=== Input Parameter GA ===")
    ukuran_pop = int(input("Masukkan Ukuran Populasi (contoh: 50): "))
    pc = float(input("Masukkan Probabilitas Crossover (contoh: 0.8): "))
    pm = float(input("Masukkan Probabilitas Mutasi (contoh: 0.1): "))
    maks_gen = int(input("Masukkan Jumlah Generasi (contoh: 100): "))
    
    panjang_krom = 20
    low, high = -10, 10
    
    # Inisialisasi
    populasi = inisialisasi_populasi(ukuran_pop, panjang_krom)
    
    for gen in range(maks_gen):
        # Hitung fitness
        fitness_data = [hitung_fitness(ind, low, high) for ind in populasi]
        fitness_values = [d[0] for d in fitness_data]
        
        populasi_anak = []
        while len(populasi_anak) < ukuran_pop:
            p1 = pemilihan_orangtua(populasi, fitness_values)
            p2 = pemilihan_orangtua(populasi, fitness_values)
            
            c1, c2 = crossover(p1, p2, pc)
            mutasi(c1, pm)
            mutasi(c2, pm)
            populasi_anak.extend([c1, c2])
        
        # Hitung fitness anak untuk seleksi survivor
        fitness_anak_data = [hitung_fitness(ind, low, high) for ind in populasi_anak[:ukuran_pop]]
        fitness_anak_values = [d[0] for d in fitness_anak_data]
        
        # Pergantian Generasi
        populasi = pergantian_generasi(populasi, populasi_anak[:ukuran_pop], fitness_values, fitness_anak_values)

    # Output Akhir
    """
    TODO: 
    1. Cari kromosom terbaik dari populasi akhir. [cite: 27]
    2. Dekode kromosom tersebut untuk mendapatkan x1 dan x2. [cite: 28]
    3. Tampilkan hasilnya ke layar.
    """
    print("\n[TUGAS TEMAN: Tampilkan Hasil Optimasi Di Sini]")

if __name__ == "__main__":
    main()