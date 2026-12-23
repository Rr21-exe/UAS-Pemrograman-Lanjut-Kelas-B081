"""Benchmark algoritma searching: skenario best, average, dan worst case.

Definisi skenario untuk setiap algoritma:
    Best    : kunci yang ditemukan pada probe pertama
              - Fibonacci : kunci yang diperiksa pada probe pertama
              - Hash      : kunci di kepala bucket
              - B-Tree    : kunci pertama di root
    Average : rata-rata probe dari SELURUH kunci yang tersimpan
    Worst   : kunci dengan probe terbanyak dari SELURUH kunci yang tersimpan
"""
from __future__ import annotations

from typing import Callable

import pandas as pd

from common.metrics import SearchResult, measure_time
from config import BTREE_MIN_DEGREE, SEARCH_TIMING_REPEAT
from searching import BTree, ChainedHashTable, fibonacci_search
from searching.fibonacci_search import first_probe_index
from sorting import merge_sort

THEORETICAL_SEARCH = pd.DataFrame(
    [
        ("Fibonacci Search", "O(1)", "O(log n)", "O(log n)", "O(1)"),
        ("Hash Search", "O(1)", "O(1)", "O(n)", "O(n + m)"),
        ("B-Tree Search", "O(1)", "O(log n)", "O(log n)", "O(n)"),
    ],
    columns=["Algoritma", "Best", "Average", "Worst", "Memori"],
)


def _time_repeated(search_fn: Callable[[int], SearchResult], key: int, times: int) -> float:
    """Mengembalikan rata-rata waktu (detik) per pencarian."""
    def _run():
        for _ in range(times):
            search_fn(key)
    _, total = measure_time(_run)
    return total / times


def _evaluate(
    name: str,
    search_fn: Callable[[int], SearchResult],
    keys: list[int],
    best_key: int,
) -> tuple[dict, dict, dict]:
    """Menghitung best, average, dan worst case untuk satu struktur pencarian."""
    probes = []
    all_found = True
    for key in keys:
        result = search_fn(key)
        probes.append(result.probes)
        all_found &= result.found

    worst_index = max(range(len(probes)), key=probes.__getitem__)
    worst_key = keys[worst_index]
    best_result = search_fn(best_key)

    return {
        "Algoritma": name,
        "Skenario": "Best",
        "Kunci uji": best_key,
        "Probe": best_result.probes,
        "Waktu/pencarian (µs)": round(_time_repeated(search_fn, best_key, SEARCH_TIMING_REPEAT) * 1e6, 3),
        "Semua kunci ditemukan": all_found,
    }, {
        "Algoritma": name,
        "Skenario": "Average",
        "Kunci uji": "semua kunci",
        "Probe": round(sum(probes) / len(probes), 3),
        "Waktu/pencarian (µs)": round(
            measure_time(lambda: [search_fn(k) for k in keys])[1] / len(keys) * 1e6, 3
        ),
        "Semua kunci ditemukan": all_found,
    }, {
        "Algoritma": name,
        "Skenario": "Worst",
        "Kunci uji": worst_key,
        "Probe": probes[worst_index],
        "Waktu/pencarian (µs)": round(_time_repeated(search_fn, worst_key, SEARCH_TIMING_REPEAT) * 1e6, 3),
        "Semua kunci ditemukan": all_found,
    }


def run_search_benchmark(raw_keys: list[int]) -> tuple[pd.DataFrame, dict]:
    """Menjalankan benchmark searching.

    Mengembalikan (tabel hasil, info struktur data untuk ditampilkan).
    """
    # Semua struktur membutuhkan data terurut/terstruktur; sorting dilakukan
    # dengan Merge Sort buatan sendiri agar konsisten dengan bagian sorting.
    sorted_keys = merge_sort(raw_keys)

    hash_table = ChainedHashTable(sorted_keys)
    btree = BTree.from_keys(sorted_keys, BTREE_MIN_DEGREE)

    def fib_search(key: int) -> SearchResult:
        return fibonacci_search(sorted_keys, key)

    rows = []
    rows.extend(
        _evaluate(
            "Fibonacci Search",
            fib_search,
            sorted_keys,
            best_key=sorted_keys[first_probe_index(len(sorted_keys))],
        )
    )
    rows.extend(
        _evaluate(
            "Hash Search",
            hash_table.search,
            sorted_keys,
            best_key=hash_table.first_key_in_head_of_bucket(),
        )
    )
    rows.extend(
        _evaluate(
            "B-Tree Search",
            btree.search,
            sorted_keys,
            best_key=btree.root_first_key(),
        )
    )

    info = {
        "Jumlah kunci": len(sorted_keys),
        "Ukuran tabel hash (m)": hash_table.size,
        "Panjang bucket terpanjang": hash_table.max_bucket_length(),
        "Tinggi B-Tree": btree.height(),
        "Minimum degree B-Tree (t)": BTREE_MIN_DEGREE,
    }
    return pd.DataFrame(rows), info
