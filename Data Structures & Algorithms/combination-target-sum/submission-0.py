from functools import reduce
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        current = []
        
        ### choise
        def backtrack(start,remaining):
            if remaining == 0: 
                result.append(current.copy())
                return
        ### decision
            for i in range(start, len(nums)):
                if nums[i] > remaining:
                    continue
                current.append(nums[i])
                backtrack(i, remaining - nums[i])
                current.pop()
                ### undo
        backtrack(0, target)
        return result
