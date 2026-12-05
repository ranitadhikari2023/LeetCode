from typing import List

class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits       # no carry left, done early
            digits[i] = 0           # 9 + 1 -> 0, carry continues left

        # all digits were 9 (e.g., [9,9,9] -> [0,0,0]) -> prepend the carry
        return [1] + digits