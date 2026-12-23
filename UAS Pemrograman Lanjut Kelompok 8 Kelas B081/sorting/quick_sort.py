"""Quick Sort (partisi Lomuto, pivot acak).

Kompleksitas:
    waktu  : O(n log n) average, O(n^2) worst (jarang terjadi karena pivot acak)
    memori : O(log n) stack rata-rata (sub-array yang lebih kecil dirakit rekursif)
    stabil : tidak
"""
from __future__ import annotations

import random
from typing import Sequence

from common.metrics import OpCounter
from sorting.order import comes_after


def quick_sort(
    data: Sequence[int],
    descending: bool = False,
    counter: OpCounter | None = None,
    seed: int | None = None,
) -> list[int]:
    """Mengembalikan salinan `data` yang sudah terurut."""
    counter = counter or OpCounter()
    arr = list(data)
    rng = random.Random(seed)
    _sort_range(arr, 0, len(arr) - 1, descending, counter, rng)
    return arr


def _sort_range(arr, lo, hi, descending, counter, rng) -> None:
    # Rekursi hanya pada sisi yang lebih kecil; sisi besar diiterasi.
    # Ini menjaga kedalaman rekursi tetap O(log n).
    while lo < hi:
        p = _partition(arr, lo, hi, descending, counter, rng)
        if p - lo < hi - p:
            _sort_range(arr, lo, p - 1, descending, counter, rng)
            lo = p + 1
        else:
            _sort_range(arr, p + 1, hi, descending, counter, rng)
            hi = p - 1


def _partition(arr, lo, hi, descending, counter, rng) -> int:
    pivot_index = rng.randint(lo, hi)
    _swap(arr, pivot_index, hi, counter)
    pivot = arr[hi]

    i = lo
    for j in range(lo, hi):
        counter.comparisons += 1
        if not comes_after(arr[j], pivot, descending):
            _swap(arr, i, j, counter)
            i += 1

    _swap(arr, i, hi, counter)
    return i


def _swap(arr, i, j, counter) -> None:
    arr[i], arr[j] = arr[j], arr[i]
    counter.moves += 1
