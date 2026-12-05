class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left_index = 0
        right_index = len(nums) - 1
        
        while left_index <= right_index:        
            half_index = (right_index - left_index) // 2 + left_index
            half_value = nums[half_index]
            print(half_value,half_index)
            if half_value == target:
                    return half_index
            if half_value < target:
                left_index = half_index + 1
            else:
                right_index = half_index - 1
            print(left_index,half_index,right_index)
        return -1

