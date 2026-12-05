from typing import List

class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)          # search space is [left, right)
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] < target:
                left = mid + 1              # answer lies to the right
            else:
                right = mid                 # nums[mid] could be the answer
        return left