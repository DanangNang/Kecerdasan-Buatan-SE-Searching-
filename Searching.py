import random
import math

# --- PARAMETER GA ---
UKURAN_POPULASI = 50
PANJANG_KROMOSOM = 40  # 20 bit untuk x1, 20 bit untuk x2
PROBABILITAS_PC = 0.8
PROBABILITAS_PM = 0.1
MAKS_GENERASI = 100
BATAS_BAWAH = -10
BATAS_ATAS = 10

# --- 1. INISIALISASI POPULASI ---
def inisialisasi_populasi():
    # Membuat populasi berisi kromosom acak (list of bits) [cite: 17]
    return [[random.randint(0, 1) for _ in range(PANJANG_KROMOSOM)] for _ in range(UKURAN_POPULASI)]

# --- 2. DEKODE KROMOSOM ---
def decode(kromosom):
    # Membagi kromosom jadi dua bagian untuk x1 dan x2 [cite: 10, 18]
    setengah = len(kromosom) // 2
    part_x1 = kromosom[:setengah]
    part_x2 = kromosom[setengah:]
    
    def bin_to_decimal(bits, low, high):
        L = len(bits)
        # Rumus dekode biner ke riil [cite: 10]
        desimal = sum(bit * (2**(L - 1 - i)) for i, bit in enumerate(bits))
        return low + desimal * (high - low) / (2**L - 1)

    x1 = bin_to_decimal(part_x1, BATAS_BAWAH, BATAS_ATAS)
    x2 = bin_to_decimal(part_x2, BATAS_BAWAH, BATAS_ATAS)
    return x1, x2

# --- 3. PERHITUNGAN FITNESS ---
def hitung_fitness(kromosom):
    x1, x2 = decode(kromosom)
    # Fungsi target sesuai soal 
    # f(x1, x2) = -(sin(x1) * cos(x2) * tan(x1+x2) + 0.5 * exp(1 - sqrt(x2^2)))
    # Karena mencari MINIMUM[cite: 3], kita bisa gunakan fitness = 1 / (f + konstanta)
    try:
        f = -(math.sin(x1) * math.cos(x2) * math.tan(x1 + x2) + 0.5 * math.exp(1 - abs(x2)))
        return 1 / (f + 1000), f # +1000 agar nilai tidak negatif & menghindari pembagian nol
    except:
        return 0, 999

# --- 4. PEMILIHAN ORANGTUA (Roulette Wheel) ---
def seleksi_orangtua(populasi, fitness_list):
    # Tulis kodingan manual tanpa library di sini:
    pass 

# --- 5. CROSSOVER (Single Point) ---
def crossover(p1, p2):
    # Tulis kodingan manual tanpa library di sini:
    pass 

# --- 6. MUTASI ---
def mutasi(kromosom):
    # Tulis kodingan manual tanpa library di sini:
    pass 

# --- MAIN LOOP (EVOLUSI) ---
populasi = inisialisasi_populasi()

for gen in range(MAKS_GENERASI):
    # Tulis kodingan manual tanpa library di sini:
    pass 

# OUTPUT AKHIR [cite: 26, 27, 28]
x1_final, x2_final = decode(kromosom_terbaik)
_, skor_f = hitung_fitness(kromosom_terbaik)

print(" ")
print("=== HASIL OPTIMASI GA ===")
print(f"Kromosom Terbaik : {kromosom_terbaik}")
print(f"Nilai x1         : {x1_final}")
print(f"Nilai x2         : {x2_final}")
print(f"Nilai Minimum f  : {skor_f}")
print(" ")