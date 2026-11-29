class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # Given: sorted array of intervals by start time
        # One new interval: [start, end]
        
        if not intervals:
            return [newInterval]

        mergedIntervals = []
        
        # Compare new with each; 3 cases:
        for i in range(len(intervals)): 
            # ends before current, so append and return
            if newInterval[1] < intervals[i][0]:
                mergedIntervals.append(newInterval)
                return mergedIntervals + intervals[i:]
        # starts after current, so append current
            elif newInterval[0] > intervals[i][1]:
                mergedIntervals.append(intervals[i])
        # otherwise: overlap: merge the two; but can still merge with others after (handle)     
            else:
                newInterval = [
                    min(intervals[i][0], newInterval[0]),
                    max(intervals[i][1], newInterval[1])
                ]
        mergedIntervals.append(newInterval)
        return mergedIntervals