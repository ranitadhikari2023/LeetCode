from typing import List
from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            # iterative find with path compression
            root = x
            while parent[root] != root:
                root = parent[root]
            while parent[x] != root:
                parent[x], x = root, parent[x]
            return root

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra == rb:
                return
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]

        for a, b in pairs:
            union(a, b)

        # Group indices by component root. Iterating i in increasing order
        # means each group's index list is already sorted.
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)

        res = [''] * n
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return ''.join(res)