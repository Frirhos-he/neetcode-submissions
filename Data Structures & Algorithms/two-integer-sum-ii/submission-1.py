class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dict_indexes = {}
        for index, value in enumerate(numbers):
            dict_indexes[value] = index

        for index, value in enumerate(numbers):
            diff = target - value
            if diff in dict_indexes:
                return [index+1, dict_indexes[diff]+1]
        return []