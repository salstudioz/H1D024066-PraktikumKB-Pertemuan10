import random
import matplotlib.pyplot as plt
from inisiasiPopulasi import inisialisasi_populasi
from EvaluasiFitness import hitung_fitness
from selection import roulette_wheel_selection
from crossover import one_point_crossover
from mutation import uniform_mutation   # NIM saya 66 -> uniform

# ========== DATA BARANG (Keuntungan, Ukuran) ==========
barang = [
    ("Barang1", 10, 5),
    ("Barang2", 40, 4),
    ("Barang3", 30, 6),
    ("Barang4", 50, 3),
    ("Barang5", 35, 7)
]
kapasitas_gudang = 15
# ======================================================

def run_ga(jumlah_generasi, jumlah_populasi, prob_crossover, prob_mutasi, kapasitas):
    jumlah_gen = len(barang)
    populasi = inisialisasi_populasi(jumlah_populasi, jumlah_gen)
    fitness_populasi = [hitung_fitness(ind, barang, kapasitas) for ind in populasi]

    best_fitness_list = []
    worst_fitness_list = []
    avg_fitness_list = []
    all_fitness = []

    best_individu = None
    best_fitness_overall = 0

    for generasi in range(jumlah_generasi):
        fitness_populasi = [hitung_fitness(ind, barang, kapasitas) for ind in populasi]

        best_fitness = max(fitness_populasi)
        worst_fitness = min(fitness_populasi)
        avg_fitness = sum(fitness_populasi) / len(fitness_populasi)

        best_fitness_list.append(best_fitness)
        worst_fitness_list.append(worst_fitness)
        avg_fitness_list.append(avg_fitness)
        all_fitness.append(fitness_populasi.copy())

        if best_fitness > best_fitness_overall:
            best_fitness_overall = best_fitness
            best_individu = populasi[fitness_populasi.index(best_fitness)]

        new_populasi = []
        used_indices = []

        while len(new_populasi) < jumlah_populasi:
            parent1, idx1 = roulette_wheel_selection(populasi, fitness_populasi)
            used_indices.append(idx1)

            available = [i for i in range(len(populasi)) if i not in used_indices]
            if not available:
                used_indices = [idx1]
                available = [i for i in range(len(populasi)) if i != idx1]

            parent2, _ = roulette_wheel_selection(
                [populasi[i] for i in available],
                [fitness_populasi[i] for i in available]
            )

            if random.random() < prob_crossover:
                anak1, anak2 = one_point_crossover(parent1, parent2)
            else:
                anak1, anak2 = parent1[:], parent2[:]

            if random.random() < prob_mutasi:
                anak1 = uniform_mutation(anak1)
            if random.random() < prob_mutasi:
                anak2 = uniform_mutation(anak2)

            new_populasi.extend([anak1, anak2])

        populasi = new_populasi[:jumlah_populasi]

    # Grafik
    plt.figure(figsize=(12,7))
    for i in range(jumlah_generasi):
        x = [i+1] * len(all_fitness[i])
        y = all_fitness[i]
        plt.scatter(x, y, color='gray', alpha=0.1)
    plt.plot(range(1, jumlah_generasi+1), best_fitness_list, 'b-', label='Keuntungan Tertinggi')
    plt.plot(range(1, jumlah_generasi+1), worst_fitness_list, 'y-', label='Keuntungan Terendah')
    plt.plot(range(1, jumlah_generasi+1), avg_fitness_list, 'r-', label='Rata-rata Keuntungan')
    plt.title('Perkembangan Keuntungan - Knapsack')
    plt.xlabel('Generasi')
    plt.ylabel('Keuntungan')
    plt.legend()
    plt.grid(True)
    plt.show()

    # Hasil
    selected_items = [barang[i][0] for i in range(len(best_individu)) if best_individu[i] == 1]
    total_untung = hitung_fitness(best_individu, barang, kapasitas)
    total_ukuran = sum([barang[i][2] for i in range(len(best_individu)) if best_individu[i] == 1])
    print("=== SOLUSI TERBAIK ===")
    print(f"Keuntungan Maksimal: {total_untung}")
    print(f"Total Ukuran: {total_ukuran} / {kapasitas}")
    print("Barang dipilih:")
    for item in selected_items:
        print(f" - {item}")

if __name__ == "__main__":
    run_ga(
        jumlah_generasi=50,
        jumlah_populasi=20,
        prob_crossover=0.5,
        prob_mutasi=0.1,
        kapasitas=kapasitas_gudang
    )