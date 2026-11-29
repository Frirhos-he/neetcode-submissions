class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = len(temperatures) * [0]
        for index, element in enumerate(temperatures):
            while stack != [] and element > temperatures[stack[-1]]:
                stacked_index = stack.pop()
                result[stacked_index] = index - stacked_index
            stack.append(index)
        return result

