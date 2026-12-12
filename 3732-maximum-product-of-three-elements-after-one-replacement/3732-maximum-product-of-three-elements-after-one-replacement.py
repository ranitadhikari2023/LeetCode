class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        M = 10**5
        first = second = 0  # two largest absolute values
        for x in nums:
            a = abs(x)
            if a > first:
                first, second = a, first
            elif a > second:
                second = a
        return M * first * second