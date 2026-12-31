class Solution(object):
    def findCenter(self, edges):
        a, b = edges[0]
        c, d = edges[1]

        # The center must appear in both of the first two edges.
        if a == c or a == d:
            return a
        return b