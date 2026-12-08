class Solution:
    def climbStairs(self, n: int) -> int:
        found = {1: 1, 2: 2}

        def ways(k):
            if k not in found:
                found[k] = ways(k - 1) + ways(k - 2)
            return found[k]

        return ways(n)