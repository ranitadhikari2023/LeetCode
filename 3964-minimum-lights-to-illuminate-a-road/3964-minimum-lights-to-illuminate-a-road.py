from typing import List

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark positions illuminated by existing working bulbs.
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        active = 0
        covered_until = -1

        for i in range(n):
            active += diff[i]

            covered_by_existing = active > 0
            covered_by_added = i <= covered_until

            if not covered_by_existing and not covered_by_added:
                # Place a new bulb as far right as possible while still
                # covering position i.
                center = min(n - 1, i + 1)
                covered_until = min(n - 1, center + 1)
                ans += 1

        return ans