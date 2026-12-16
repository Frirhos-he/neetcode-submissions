class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result:List[int] = []
        current = []

        cleaned_candidates = [value for value in candidates if value <= target]
        cleaned_candidates.sort()
        def backtracking(index:int, current_sum):
            if current_sum == target:
                result.append(current.copy())
            if current_sum > target:
                return
            for i in range(index, len(cleaned_candidates)):
                if i > index and cleaned_candidates[i] == cleaned_candidates[i-1]:
                    continue
                if current_sum + cleaned_candidates[i] > target:
                    break
                current_value = cleaned_candidates[i]
                current.append(current_value)
                backtracking(i+1, current_sum + current_value)
                current.pop()
            return
        backtracking(0, 0)
        return result