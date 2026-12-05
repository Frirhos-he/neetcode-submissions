"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        sorted_start_intervals = [interval.start for interval in intervals]
        sorted_stop_intervals = [interval.end for interval in intervals]
        sorted_start_intervals.sort()
        sorted_stop_intervals.sort()
        result = e = 0
        for start in sorted_start_intervals:
            if start < sorted_stop_intervals[e]:
                result += 1
            else:
                e += 1
        return result