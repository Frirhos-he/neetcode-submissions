class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        found_values = set()
        for value in nums:
            if value in found_values:
                return True
            found_values.add(value)
        return False