# Praktikum Kecerdasan Buatan - Pertemuan 10

**Nama:** Salma Faizatul J  
**NIM:** H1D024066

## Data Barang

| Barang | Keuntungan | Ukuran |
|--------|------------|--------|
| Barang1| 10         | 5      |
| Barang2| 40         | 4      |
| Barang3| 30         | 6      |
| Barang4| 50         | 3      |
| Barang5| 35         | 7      |

**Kapasitas Maksimal Gudang:** 15

## Metode (berdasarkan NIM)

- Seleksi: Roulette Wheel (digit 6 mod 3 = 0)
- Crossover: One Point (digit 6 mod 3 = 0)
- Mutasi: Uniform (jumlah 6+6=12 → digit terakhir 2)

## Cara Menjalankan

```bash
pip install matplotlib
python main.py