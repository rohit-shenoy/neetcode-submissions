"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        events = [] # stores (timestamp, delta = +1 / -1)

        for interval in intervals:
            events.append((interval.start, +1))
            events.append((interval.end, -1))
        
        # sort, ones ending at same time are -1 first so no conflicts
        events.sort(key = lambda x:x[0])

        currentMeetings = 0
        for _, attending in events:
            currentMeetings += attending

            if currentMeetings > 1:
                return False
        return True
