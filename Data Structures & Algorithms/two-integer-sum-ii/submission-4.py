class Solution:

    # dict_indexes = {}
    #     for index, value in enumerate(numbers):
    #         dict_indexes[value] = index

    #     for index, value in enumerate(numbers):
    #         diff = target - value
    #         if diff in dict_indexes:
    #             return [index+1, dict_indexes[diff]+1]
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        left_index = 0
        right_index = len(numbers) - 1
        while left_index < right_index:
            summation = numbers[left_index] + numbers[right_index]
            if summation > target:
                right_index-=1
            elif summation < target:
                left_index +=1
            elif summation == target:
                return [left_index+1,right_index+1]
        return []