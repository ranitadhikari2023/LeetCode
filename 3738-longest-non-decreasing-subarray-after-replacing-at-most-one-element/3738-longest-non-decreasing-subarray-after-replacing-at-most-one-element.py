class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 1:
            return n
        
        # left[i]: length of longest non-decreasing subarray ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1
        
        # right[i]: length of longest non-decreasing subarray starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1
        
        # Maximum without any replacement
        ans = max(left)
        
        # Try replacing each index i
        for i in range(n):
            # Case 1: only left side + the replaced element
            left_len = left[i - 1] if i > 0 else 0
            # Case 2: only right side + the replaced element
            right_len = right[i + 1] if i < n - 1 else 0
            
            # Always possible to take left + 1 or 1 + right
            ans = max(ans, left_len + 1, right_len + 1)
            
            # Case 3: both sides if we can choose a value x with
            # nums[i-1] <= x <= nums[i+1]
            if i > 0 and i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left_len + 1 + right_len)
        
        return ans