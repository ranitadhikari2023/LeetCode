from collections import defaultdict
from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = defaultdict(set)
        for old, new in mappings:
            mp[old].add(new)

        n, m = len(s), len(sub)

        for i in range(n - m + 1):
            for j in range(m):
                c = s[i + j]
                d = sub[j]
                if c != d and c not in mp[d]:
                    break
            else:
                return True

        return False