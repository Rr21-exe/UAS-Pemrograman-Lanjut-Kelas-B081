"""B-Tree dengan operasi insert dan search (mengikuti algoritma CLRS).

Parameter:
    t (minimum degree) : setiap node non-root berisi t-1 sampai 2t-1 kunci.

Kompleksitas:
    best    : O(1)        (kunci berada di root, posisi pertama)
    average : O(log_t n)  (tinggi pohon)
    worst   : O(log_t n)
    memori  : O(n)

probes = jumlah perbandingan kunci selama pencarian (termasuk pengecekan
kesamaan di setiap node yang dikunjungi).
"""
from __future__ import annotations

import bisect
from typing import Iterable

from common.metrics import SearchResult


class BTreeNode:
    __slots__ = ("keys", "children", "leaf")

    def __init__(self, leaf: bool = True) -> None:
        self.keys: list[int] = []
        self.children: list["BTreeNode"] = []
        self.leaf = leaf


class BTree:
    def __init__(self, min_degree: int = 32) -> None:
        if min_degree < 2:
            raise ValueError("min_degree minimal 2")
        self.t = min_degree
        self.root = BTreeNode(leaf=True)
        self._max_keys = 2 * self.t - 1

    # ------------------------------------------------------------------ insert
    @classmethod
    def from_keys(cls, keys: Iterable[int], min_degree: int = 32) -> "BTree":
        tree = cls(min_degree)
        for key in keys:
            tree.insert(key)
        return tree

    def insert(self, key: int) -> None:
        if len(self.root.keys) == self._max_keys:
            # Root penuh: tinggi pohon bertambah satu.
            new_root = BTreeNode(leaf=False)
            new_root.children.append(self.root)
            self._split_child(new_root, 0)
            self.root = new_root
        self._insert_non_full(self.root, key)

    def _split_child(self, parent: BTreeNode, index: int) -> None:
        """Memecah anak penuh parent.children[index] menjadi dua node."""
        t = self.t
        full = parent.children[index]
        right = BTreeNode(leaf=full.leaf)

        median = full.keys[t - 1]
        right.keys = full.keys[t:]
        full.keys = full.keys[: t - 1]

        if not full.leaf:
            right.children = full.children[t:]
            full.children = full.children[:t]

        parent.keys.insert(index, median)
        parent.children.insert(index + 1, right)

    def _insert_non_full(self, node: BTreeNode, key: int) -> None:
        while not node.leaf:
            index = bisect.bisect_left(node.keys, key)
            child = node.children[index]
            if len(child.keys) == self._max_keys:
                self._split_child(node, index)
                if key > node.keys[index]:
                    index += 1
                child = node.children[index]
            node = child
        bisect.insort(node.keys, key)

    # ------------------------------------------------------------------ search
    def search(self, key: int) -> SearchResult:
        probes = 0
        node = self.root
        while True:
            index = 0
            while index < len(node.keys) and node.keys[index] < key:
                probes += 1
                index += 1

            if index < len(node.keys):
                probes += 1
                if node.keys[index] == key:
                    return SearchResult(found=True, probes=probes)

            if node.leaf:
                return SearchResult(found=False, probes=probes)
            node = node.children[index]

    def root_first_key(self) -> int:
        """Kunci pertama di root (dipakai untuk best case)."""
        if not self.root.keys:
            raise ValueError("B-Tree kosong")
        return self.root.keys[0]

    def height(self) -> int:
        h, node = 1, self.root
        while not node.leaf:
            node = node.children[0]
            h += 1
        return h
