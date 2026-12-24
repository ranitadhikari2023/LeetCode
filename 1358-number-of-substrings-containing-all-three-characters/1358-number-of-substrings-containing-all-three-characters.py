class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        last = [-1, -1, -1]  # last positions of 'a', 'b', 'c'
        ans = 0

        for i, ch in enumerate(s):
            last[ord(ch) - ord('a')] = i

            if last[0] != -1 and last[1] != -1 and last[2] != -1:
                ans += min(last) + 1

        return ans