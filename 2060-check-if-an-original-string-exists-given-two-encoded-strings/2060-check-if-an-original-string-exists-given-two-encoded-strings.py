from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        # max_remaining(s)[i] = maximum original length that suffix s[i:]
        # can represent. Digits may be split, so take the best partition.
        def max_remaining(s: str):
            L = len(s)
            dp = [0] * (L + 1)

            for i in range(L - 1, -1, -1):
                if s[i].isalpha():
                    dp[i] = 1 + dp[i + 1]
                else:
                    num = 0
                    best = 0
                    for k in range(i, L):
                        if not s[k].isdigit():
                            break
                        num = num * 10 + (ord(s[k]) - ord('0'))
                        best = max(best, num + dp[k + 1])
                    dp[i] = best

            return dp

        max1 = max_remaining(s1)
        max2 = max_remaining(s2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # diff = length represented by processed s1 prefix
            #      - length represented by processed s2 prefix
            #
            # diff > 0: s1 is ahead; s2 must consume more characters.
            # diff < 0: s2 is ahead; s1 must consume more characters.

            # Pruning: the side that is behind cannot catch up.
            if diff > max2[j] or -diff > max1[i]:
                return False

            if i == n and j == m:
                return diff == 0

            if diff == 0:
                # At equal lengths, process a digit from s1 first.
                if i < n and s1[i].isdigit():
                    num = 0
                    for k in range(i, n):
                        if not s1[k].isdigit():
                            break
                        num = num * 10 + (ord(s1[k]) - ord('0'))
                        if dfs(k + 1, j, num):
                            return True
                    return False

                # Or process a digit from s2.
                if j < m and s2[j].isdigit():
                    num = 0
                    for k in range(j, m):
                        if not s2[k].isdigit():
                            break
                        num = num * 10 + (ord(s2[k]) - ord('0'))
                        if dfs(i, k + 1, -num):
                            return True
                    return False

                # Both are letters: they must match.
                if i < n and j < m and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)

                return False

            elif diff > 0:
                # s1 is ahead, so consume from s2.
                if j == m:
                    return False

                if s2[j].isdigit():
                    num = 0
                    for k in range(j, m):
                        if not s2[k].isdigit():
                            break
                        num = num * 10 + (ord(s2[k]) - ord('0'))
                        if dfs(i, k + 1, diff - num):
                            return True
                    return False

                # s2 letter fills one wildcard character from s1.
                return dfs(i, j + 1, diff - 1)

            else:
                # s2 is ahead, so consume from s1.
                if i == n:
                    return False

                if s1[i].isdigit():
                    num = 0
                    for k in range(i, n):
                        if not s1[k].isdigit():
                            break
                        num = num * 10 + (ord(s1[k]) - ord('0'))
                        if dfs(k + 1, j, diff + num):
                            return True
                    return False

                # s1 letter fills one wildcard character from s2.
                return dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)