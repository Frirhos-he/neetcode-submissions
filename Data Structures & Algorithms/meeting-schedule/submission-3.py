"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sorted_start_intervals = intervals.copy()
        sorted_start_intervals.sort(key= lambda x: x.start)
        previous_end = float('-inf')
        for interval in sorted_start_intervals:
            print(interval.start, interval.end, interval.start < previous_end)
            if interval.start < previous_end:
                return False
            previous_end = interval.end
        return True