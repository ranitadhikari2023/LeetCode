from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def sum_of_extremes(is_max: bool) -> int:
            # Stack holds indices; monotonic so that top is the closest candidate boundary
            total = 0
            stack = []
            # Iterate with a sentinel at index n to flush the stack
            for i in range(n + 1):
                cur = nums[i] if i < n else (float('inf') if is_max else float('-inf'))
                while stack and (
                    (is_max and nums[stack[-1]] <= cur) or
                    (not is_max and nums[stack[-1]] >= cur)
                ):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += nums[mid] * (mid - left) * (i - mid)
                stack.append(i)
            return total

        return sum_of_extremes(True) - sum_of_extremes(False)