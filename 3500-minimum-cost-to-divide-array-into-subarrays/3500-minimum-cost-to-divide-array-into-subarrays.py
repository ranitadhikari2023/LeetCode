from collections import deque
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        dp = [0] * (n + 1)
        # Each line is (slope, intercept) = (-C[j], dp[j])
        dq = deque([(0, 0)])  # j = 0

        def bad(l1, l2, l3):
            # l2 is unnecessary if l1 and l3 intersect at or before l1 and l2 do
            return (l3[1] - l1[1]) * (l1[0] - l2[0]) <= (l2[1] - l1[1]) * (l1[0] - l3[0])

        for i in range(1, n + 1):
            x = P[i] + k
            # Pop front while the next line gives a smaller value at x
            while len(dq) >= 2 and dq[1][0] * x + dq[1][1] <= dq[0][0] * x + dq[0][1]:
                dq.popleft()
            m, b = dq[0]
            dp[i] = P[i] * C[i] + k * C[n] + m * x + b

            # Insert the new line for j = i
            new = (-C[i], dp[i])
            while len(dq) >= 2 and bad(dq[-2], dq[-1], new):
                dq.pop()
            dq.append(new)

        return dp[n]