class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        i = 0
        n = len(s)

        for word in words:
            for ch in word:
                # s ended in the middle of a word, or characters differ
                if i == n or s[i] != ch:
                    return False
                i += 1

            # s must end exactly at a word boundary
            if i == n:
                return True

        return False