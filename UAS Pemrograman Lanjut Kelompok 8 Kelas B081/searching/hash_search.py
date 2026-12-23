"""Hash Search dengan tabel hash berantai (separate chaining).

Fungsi hash : metode pembagian, h(k) = k mod m, dengan m bilangan prima.
Collision   : setiap bucket berisi list kunci yang memiliki hash sama.

Kompleksitas:
    best    : O(1)   (kunci berada di kepala bucket)
    average : O(1)   (faktor beban alpha = n/m dijaga sekitar 0.5)
    worst   : O(n)   (semua kunci jatuh di satu bucket)
    memori  : O(n + m)
"""
from __future__ import annotations

from typing import Iterable

from common.metrics import SearchResult


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def next_prime(n: int) -> int:
    """Bilangan prima terkecil yang >= n."""
    while not _is_prime(n):
        n += 1
    return n


class ChainedHashTable:
    """Tabel hash dengan chaining. Setiap entri menyimpan (kunci, indeks)."""

    LOAD_FACTOR = 0.5  # target alpha = n / m

    def __init__(self, keys: Iterable[int]) -> None:
        keys = list(keys)
        self.size = next_prime(max(2, int(len(keys) / self.LOAD_FACTOR)))
        self.buckets: list[list[tuple[int, int]]] = [[] for _ in range(self.size)]
        for index, key in enumerate(keys):
            self.buckets[self._hash(key)].append((key, index))

    def _hash(self, key: int) -> int:
        return key % self.size

    def search(self, key: int) -> SearchResult:
        """Mencari `key`. probes = jumlah perbandingan kunci di dalam bucket."""
        bucket = self.buckets[self._hash(key)]
        probes = 0
        for stored_key, _ in bucket:
            probes += 1
            if stored_key == key:
                return SearchResult(found=True, probes=probes)
        return SearchResult(found=False, probes=probes)

    def first_key_in_head_of_bucket(self) -> int:
        """Mengembalikan satu kunci yang berada di kepala bucket (untuk best case)."""
        for bucket in self.buckets:
            if bucket:
                return bucket[0][0]
        raise ValueError("Tabel hash kosong")

    def max_bucket_length(self) -> int:
        return max(len(bucket) for bucket in self.buckets)
