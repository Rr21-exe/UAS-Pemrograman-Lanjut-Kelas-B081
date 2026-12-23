"""Fibonacci Search pada array terurut ascending.

Pencarian membagi array menggunakan bilangan Fibonacci, bukan dengan
pembagian tengah seperti Binary Search. Hanya penjumlahan dan pengurangan
yang dipakai untuk menentukan posisi probe.

Kompleksitas:
    best    : O(1)      (probe pertama langsung menemukan kunci)
    average : O(log n)
    worst   : O(log n)
    memori  : O(1)
"""
from __future__ import annotations

from typing import Sequence

from common.metrics import SearchResult


def _initial_fibs(n: int) -> tuple[int, int, int]:
    """Mengembalikan (F(m), F(m-1), F(m-2)) untuk F(m) terkecil yang >= n."""
    fib_m2, fib_m1 = 0, 1
    fib_m = fib_m2 + fib_m1
    while fib_m < n:
        fib_m2, fib_m1 = fib_m1, fib_m
        fib_m = fib_m2 + fib_m1
    return fib_m, fib_m1, fib_m2


def first_probe_index(n: int) -> int:
    """Indeks yang diperiksa pada probe pertama untuk array berukuran n."""
    _, _, fib_m2 = _initial_fibs(n)
    return min(fib_m2 - 1, n - 1)


def fibonacci_search(arr: Sequence[int], target: int) -> SearchResult:
    """Mencari `target` pada `arr` yang sudah terurut ascending."""
    n = len(arr)
    if n == 0:
        return SearchResult(found=False, probes=0)

    fib_m, fib_m1, fib_m2 = _initial_fibs(n)
    offset = -1  # indeks terakhir yang sudah dipastikan lebih kecil dari target
    probes = 0

    while fib_m > 1:
        index = min(offset + fib_m2, n - 1)
        probes += 1
        value = arr[index]

        if value < target:
            # Kiri dibuang: geser 1 langkah
            fib_m, fib_m1, fib_m2 = fib_m1, fib_m2, fib_m1 - fib_m2
            offset = index
        elif value > target:
            # Kanan dibuang: geser 2 langkah
            fib_m, fib_m1, fib_m2 = fib_m2, fib_m1 - fib_m2, 2 * fib_m2 - fib_m1
        else:
            return SearchResult(found=True, probes=probes)

    # Sisa satu kandidat: indeks offset + 1.
    if fib_m == 1 and offset + 1 < n:
        probes += 1
        if arr[offset + 1] == target:
            return SearchResult(found=True, probes=probes)

    return SearchResult(found=False, probes=probes)
