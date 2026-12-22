from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)

        # Already at most k distinct characters
        if len(freq) <= k:
            return 0

        # We must remove all occurrences of some characters.
        # To minimize deletions, remove the least frequent characters.
        counts = sorted(freq.values())
        chars_to_remove = len(freq) - k

        return sum(counts[:chars_to_remove])