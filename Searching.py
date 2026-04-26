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
    parents = []
    sum_fitness = sum(fitness_values)
    norm_fitness = [x/sum_fitness for x in fitness_values]
    cumulative_fitness = []
    start = 0
    
    for norm_value in norm_fitness:
        start+=norm_value
        cumulative_fitness.append(start)
    
    for n in range(2):
        rand_number = random.uniform(0,1)
        individual_number = 0
        
        for score in cumulative_fitness:
            if(rand_number<=score):
                parents.append(populasi[individual_number])
                break
            individual_number+=1
    
    return parents


# --- 5. CROSSOVER (PINDAH SILANG) [cite: 21] ---
def crossover(p1, p2, pc):
    if random.random()<pc:
        titik_potong = random.randint(1, len(p1) - 1)
        offspring1 = p1[:titik_potong] + p2[titik_potong:]
        offspring2 = p2[:titik_potong] + p1[titik_potong:]
    else:
        offspring1 = p1[:]
        offspring2 = p2[:]

    return offspring1, offspring2


# --- 6. MUTASI [cite: 22] ---
def mutasi(kromosom, pm):
    for i in range(len(kromosom)):
        if random.random()<pm:
            kromosom[i] = 1 - kromosom[i]

    return kromosom    
    

# --- 7. PERGANTIAN GENERASI (Seleksi Survivor) [cite: 23] ---
def pergantian_generasi(populasi_lama, populasi_baru, fitness_lama, fitness_baru):
    idx = sorted(range(len(fitness_lama)),
                            key=lambda i: fitness_lama[i],
                            reverse=True)[0]
    
    elite_individual = populasi_lama[idx]
    elite_fitness = fitness_lama[idx]

    populasi_baru.insert(0, elite_individual)
    fitness_baru.insert(0, elite_fitness)

    return populasi_baru[:len(populasi_lama)]
    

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
            parents = pemilihan_orangtua(populasi, fitness_values)
            p1 = parents[0]
            p2 = parents[1]

            c1, c2 = crossover(p1, p2, pc)
            mutasi(c1, pm)
            mutasi(c2, pm)
            populasi_anak.extend([c1, c2])
        
        # Hitung fitness anak untuk seleksi survivor
        fitness_anak_data = [hitung_fitness(ind, low, high) for ind in populasi_anak[:ukuran_pop]]
        fitness_anak_values = [d[0] for d in fitness_anak_data]
        
        # Pergantian Generasi
        populasi = pergantian_generasi(populasi, populasi_anak[:ukuran_pop], fitness_values, fitness_anak_values)

    # --- 1. Cari kromosom terbaik dari populasi akhir ---
    #hitung fitness akhir
    fitness_akhir = [hitung_fitness(ind, low, high)[0] for ind in populasi]

    #cari indeks nilai fitness maks
    indeks_terbaik = fitness_akhir.index(max(fitness_akhir))

    #ambil kromosom terbaik dan nilai fitness-nya
    kromosom_terbaik = populasi[indeks_terbaik]
    fitness_terbaik = fitness_akhir[indeks_terbaik]

    # --- 2. Dekode kromosom tersebut untuk mendapatkan x1 dan x2 ---
    #decode kromosom
    x1_terbaik, x2_terbaik = decode(kromosom_terbaik, low, high)

    #hitung nilai f(x1, x2)
    _, nilai_objektif = hitung_fitness(kromosom_terbaik, low, high)

    # --- 3. Tampilkan hasilnya ke layar ---
    print("\n" + "="*40)
    print("      HASIL OPTIMASI ALGORITMA GENETIKA")
    print("="*40)
    print(f"Kromosom Terbaik : {kromosom_terbaik}")
    print(f"Nilai x1         : {x1_terbaik:.6f}")
    print(f"Nilai x2         : {x2_terbaik:.6f}")
    print(f"Nilai f(x1, x2)  : {nilai_objektif:.6f}")
    print(f"Nilai Fitness    : {fitness_terbaik:.6f}")
    print("="*40)

if __name__ == "__main__":
    main()