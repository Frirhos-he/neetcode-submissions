class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        biggest_jump = 0
        for i, jump in enumerate(nums):
            if i > biggest_jump:
                return False
            biggest_jump = max(biggest_jump, i + jump)
        return True