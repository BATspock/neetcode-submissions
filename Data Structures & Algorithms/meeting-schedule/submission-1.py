"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        
        if len(intervals) == 0:
            return True

        meetings = []
        for interval in intervals:
            meetings.append((interval.start, interval.end))

        meetings.sort()
        end_time = meetings[0][1]
        for start, end in meetings[1:]:

            if start < end_time:
                return False

            end_time = end

        return True 