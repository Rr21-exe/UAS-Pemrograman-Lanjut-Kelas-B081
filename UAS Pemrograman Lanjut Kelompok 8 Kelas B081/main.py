"""Titik masuk program: benchmark sorting dan searching pada train.csv.

Cara menjalankan (dari folder proyek):
    python main.py
"""
from __future__ import annotations

from benchmark.search_benchmark import THEORETICAL_SEARCH, run_search_benchmark
from benchmark.sort_benchmark import THEORETICAL_SORT, run_sort_benchmark
from config import KEY_COLUMN, RESULTS_DIR
from data_loader import extract_keys, load_dataset


def _print_section(title: str) -> None:
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    _print_section("1. Memuat dataset")
    df = load_dataset()
    raw_keys = extract_keys(df)
    print(f"Jumlah baris : {len(df):,}")
    print(f"Kolom kunci  : {KEY_COLUMN}")
    print(f"Kunci unik   : {len(set(raw_keys)):,}")
    print(f"Rentang      : {min(raw_keys)} s.d. {max(raw_keys)}")

    _print_section("2. Benchmark SORTING (data mentah -> ascending & descending)")
    sort_results = run_sort_benchmark(raw_keys)
    print(sort_results.to_string(index=False))
    print("\nKompleksitas teoretis:")
    print(THEORETICAL_SORT.to_string(index=False))
    sort_results.to_csv(RESULTS_DIR / "hasil_sorting.csv", index=False)

    _print_section("3. Benchmark SEARCHING (best, average, worst case)")
    search_results, info = run_search_benchmark(raw_keys)
    for label, value in info.items():
        print(f"{label:<30}: {value}")
    print()
    print(search_results.to_string(index=False))
    print("\nKompleksitas teoretis:")
    print(THEORETICAL_SEARCH.to_string(index=False))
    search_results.to_csv(RESULTS_DIR / "hasil_searching.csv", index=False)

    _print_section("Selesai")
    print(f"Hasil tersimpan di: {RESULTS_DIR}")


if __name__ == "__main__":
    main()
