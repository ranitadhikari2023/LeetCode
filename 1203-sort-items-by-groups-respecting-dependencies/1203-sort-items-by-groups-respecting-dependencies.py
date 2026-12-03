from collections import deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # Give each ungrouped item its own singleton group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_adj = [[] for _ in range(n)]
        item_indeg = [0] * n
        grp_adj = [[] for _ in range(m)]
        grp_indeg = [0] * m

        for i in range(n):
            gi = group[i]
            for j in beforeItems[i]:
                item_adj[j].append(i)
                item_indeg[i] += 1
                gj = group[j]
                if gj != gi:
                    grp_adj[gj].append(gi)   # duplicate edges are fine:
                    grp_indeg[gi] += 1       # indegree counts match multiplicity

        def topo(size, adj, indeg):
            q = deque(v for v in range(size) if indeg[v] == 0)
            order = []
            while q:
                v = q.popleft()
                order.append(v)
                for w in adj[v]:
                    indeg[w] -= 1
                    if indeg[w] == 0:
                        q.append(w)
            return order if len(order) == size else []

        item_order = topo(n, item_adj, item_indeg)
        if not item_order:
            return []
        group_order = topo(m, grp_adj, grp_indeg)
        if not group_order:
            return []

        # Bucket items by group, preserving item topological order
        buckets = [[] for _ in range(m)]
        for it in item_order:
            buckets[group[it]].append(it)

        return [it for g in group_order for it in buckets[g]]