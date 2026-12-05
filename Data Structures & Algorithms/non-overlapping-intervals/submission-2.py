class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[1])
        removed = 0
        max_end = float('-inf')
        for start, end in intervals:
            if start < max_end:
                removed+=1
            else:
                max_end = end
        return removed