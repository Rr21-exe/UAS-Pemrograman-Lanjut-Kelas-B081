"""Uji kebenaran setiap algoritma pada data kecil dan acak.

Jalankan dengan:  python test_algorithms.py
"""
from __future__ import annotations

import random

from searching import BTree, ChainedHashTable, fibonacci_search
from searching.fibonacci_search import first_probe_index
from sorting import heap_sort, merge_sort, quick_sort


def test_sorting(trials: int = 200) -> None:
    rng = random.Random(0)
    for _ in range(trials):
        size = rng.randint(0, 60)
        data = rng.sample(range(1000), size)  # kunci unik
        for descending in (False, True):
            expected = sorted(data, reverse=descending)
            assert merge_sort(data, descending) == expected
            assert quick_sort(data, descending, seed=1) == expected
            assert heap_sort(data, descending) == expected
    print("[OK] sorting: merge, quick, heap")


def test_searching(trials: int = 200) -> None:
    rng = random.Random(1)
    for _ in range(trials):
        size = rng.randint(1, 300)
        keys = sorted(rng.sample(range(10_000), size))
        table = ChainedHashTable(keys)
        tree = BTree.from_keys(keys, min_degree=rng.randint(2, 8))
        key_set = set(keys)

        present = keys
        absent = [k for k in range(0, 10_000, 97) if k not in key_set][:30]

        for key in present:
            assert fibonacci_search(keys, key).found
            assert table.search(key).found
            assert tree.search(key).found
        for key in absent:
            assert not fibonacci_search(keys, key).found
            assert not table.search(key).found
            assert not tree.search(key).found

        # Best case Fibonacci: kunci pada probe pertama ditemukan dalam 1 probe.
        assert fibonacci_search(keys, keys[first_probe_index(size)]).probes == 1
    print("[OK] searching: fibonacci, hash, B-tree")


if __name__ == "__main__":
    test_sorting()
    test_searching()
    print("Semua uji lulus.")
