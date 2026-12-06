class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = maxEnd = float('-inf')
        for element in nums:
            maxEnd = max(element, maxEnd + element)
            res = max(maxEnd,res)
        return res