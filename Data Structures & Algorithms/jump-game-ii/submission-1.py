from functools import cache

class Solution:
    # def jump(self, nums: List[int]) -> int:
    #     n = len(nums)

    #     def dfs(i):
    #         if i >= n - 1:
    #             return 0
    #         min_route = float('inf')
    #         for step in range(1, nums[i] + 1):
    #             min_route = min(min_route, dfs(step+i)+1)
    #         return min_route
    #     return dfs(0)
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        
        @cache
        def dfs(i):
            if i >= n - 1:
                return 0
            min_route = float('inf')
            for step in range(1, nums[i] + 1):
                min_route = min(min_route, dfs(step+i)+1)
            return min_route
        return dfs(0)