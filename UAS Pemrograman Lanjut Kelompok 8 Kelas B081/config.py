"""Konfigurasi global proyek."""
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "data" / "train.csv"
RESULTS_DIR = PROJECT_DIR / "hasil"

# Seed untuk pivot acak Quick Sort agar hasil benchmark dapat direproduksi.
RANDOM_SEED = 42

# Kolom yang dipakai sebagai kunci untuk sorting dan searching.
# 'id' bernilai unik, sehingga cocok untuk semua algoritma searching.
KEY_COLUMN = "id"

# Jumlah pengulangan untuk pengukuran waktu search (best/worst case)
# agar hasil waktu tidak terlalu dipengaruhi noise.
SEARCH_TIMING_REPEAT = 1000

# Parameter B-Tree: minimum degree t (setiap node berisi t-1 .. 2t-1 kunci).
BTREE_MIN_DEGREE = 32
