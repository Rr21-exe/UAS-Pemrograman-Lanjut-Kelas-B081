"""Merge Sort (top-down, menggunakan buffer tambahan).

Kompleksitas:
    waktu  : O(n log n) untuk best, average, dan worst case
    memori : O(n) untuk buffer tambahan
    stabil : ya
"""
from __future__ import annotations

from typing import Sequence

from common.metrics import OpCounter
from sorting.order import comes_after


def merge_sort(
    data: Sequence[int],
    descending: bool = False,
    counter: OpCounter | None = None,
) -> list[int]:
    """Mengembalikan salinan `data` yang sudah terurut."""
    counter = counter or OpCounter()
    arr = list(data)
    buffer = [None] * len(arr)
    _sort_range(arr, buffer, 0, len(arr), descending, counter)
    return arr


def _sort_range(arr, buffer, lo, hi, descending, counter) -> None:
    if hi - lo <= 1:
        return
    mid = (lo + hi) // 2
    _sort_range(arr, buffer, lo, mid, descending, counter)
    _sort_range(arr, buffer, mid, hi, descending, counter)
    _merge(arr, buffer, lo, mid, hi, descending, counter)


def _merge(arr, buffer, lo, mid, hi, descending, counter) -> None:
    i, j, k = lo, mid, lo
    while i < mid and j < hi:
        counter.comparisons += 1
        if comes_after(arr[i], arr[j], descending):
            buffer[k] = arr[j]
            j += 1
        else:
            buffer[k] = arr[i]
            i += 1
        k += 1

    while i < mid:
        buffer[k] = arr[i]
        i += 1
        k += 1
    while j < hi:
        buffer[k] = arr[j]
        j += 1
        k += 1

    arr[lo:hi] = buffer[lo:hi]
    counter.moves += hi - lo
