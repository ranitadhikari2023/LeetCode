class Solution:
    def magicalString(self, n: int) -> int:
        if n <= 0:
            return 0

        s = [1, 2, 2]
        i = 2  # pointer to the group length

        while len(s) < n:
            # Next value alternates between 1 and 2
            next_val = 3 - s[-1]
            count = s[i]

            s.extend([next_val] * count)
            i += 1

        return s[:n].count(1)