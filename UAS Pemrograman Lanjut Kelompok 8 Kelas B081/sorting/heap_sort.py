"""Heap Sort (in-place, menggunakan binary heap).

Kompleksitas:
    waktu  : O(n log n) untuk best, average, dan worst case
    memori : O(1) tambahan (in-place)
    stabil : tidak
"""
from __future__ import annotations

from typing import Sequence

from common.metrics import OpCounter
from sorting.order import comes_after


def heap_sort(
    data: Sequence[int],
    descending: bool = False,
    counter: OpCounter | None = None,
) -> list[int]:
    """Mengembalikan salinan `data` yang sudah terurut."""
    counter = counter or OpCounter()
    arr = list(data)
    size = len(arr)

    # Bangun heap dari bawah ke atas.
    for start in range(size // 2 - 1, -1, -1):
        _sift_down(arr, start, size, descending, counter)

    # Ambil elemen teratas heap satu per satu ke posisi akhir.
    for end in range(size - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        counter.moves += 1
        _sift_down(arr, 0, end, descending, counter)

    return arr


def _sift_down(arr, root, size, descending, counter) -> None:
    while True:
        left = 2 * root + 1
        if left >= size:
            return

        child = left
        right = left + 1
        if right < size:
            counter.comparisons += 1
            if comes_after(arr[right], arr[left], descending):
                child = right

        counter.comparisons += 1
        if not comes_after(arr[child], arr[root], descending):
            return

        arr[root], arr[child] = arr[child], arr[root]
        counter.moves += 1
        root = child
