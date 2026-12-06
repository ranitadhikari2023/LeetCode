class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x

        lo, hi = 1, x // 2   # sqrt(x) <= x/2 for x >= 2
        ans = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if mid * mid <= x:
                ans = mid        # mid is a candidate; try larger
                lo = mid + 1
            else:
                hi = mid - 1
        return ans