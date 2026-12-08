class Solution:
    def fibonacci(self, n: int, found:dict[int]):
        if n in found:
            return n
        if found.get(n-1) is None:
            self.fibonacci(n-1, found)
        print(found)
        found[n] = found[n-1] + found[n-2]
        return found[n]

    def climbStairs(self, n: int) -> int:
        return self.fibonacci(n,{1:1, 2:2})