"""Benchmark algoritma sorting: skenario ascending dan descending dari data mentah."""
from __future__ import annotations

from functools import partial

import pandas as pd

from common.metrics import OpCounter, measure_peak_memory, measure_time
from config import RANDOM_SEED
from sorting import heap_sort, merge_sort, quick_sort

SORT_RUNNERS = {
    "Merge Sort": merge_sort,
    "Quick Sort": partial(quick_sort, seed=RANDOM_SEED),
    "Heap Sort": heap_sort,
}

SCENARIOS = {
    "Data mentah -> Ascending": False,
    "Data mentah -> Descending": True,
}

# Kompleksitas teoretis (untuk dibandingkan dengan hasil pengukuran).
THEORETICAL_SORT = pd.DataFrame(
    [
        ("Merge Sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "Ya"),
        ("Quick Sort", "O(n log n)", "O(n log n)", "O(n^2)", "O(log n)", "Tidak"),
        ("Heap Sort", "O(n log n)", "O(n log n)", "O(n log n)", "O(1)", "Tidak"),
    ],
    columns=["Algoritma", "Best", "Average", "Worst", "Memori", "Stabil"],
)


def run_sort_benchmark(raw_keys: list[int]) -> pd.DataFrame:
    rows = []
    for scenario, descending in SCENARIOS.items():
        expected = sorted(raw_keys, reverse=descending)
        for name, sort_fn in SORT_RUNNERS.items():
            counter = OpCounter()
            result, seconds = measure_time(
                sort_fn, raw_keys, descending=descending, counter=counter
            )

            _, peak_bytes = measure_peak_memory(
                sort_fn, raw_keys, descending=descending, counter=OpCounter()
            )

            rows.append(
                {
                    "Skenario": scenario,
                    "Algoritma": name,
                    "Waktu (detik)": round(seconds, 4),
                    "Perbandingan": counter.comparisons,
                    "Pemindahan": counter.moves,
                    "Memori puncak (KB)": round(peak_bytes / 1024, 1),
                    "Hasil benar": result == expected,
                }
            )
    return pd.DataFrame(rows)
