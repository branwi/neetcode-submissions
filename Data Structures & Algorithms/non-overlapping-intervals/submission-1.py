class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        l = intervals[0][0]
        r = intervals[0][1]

        overlaps = 0
        for i in range(1, len(intervals)):
            if intervals[i][0] >= l and intervals[i][0] < r:
                overlaps += 1
                
                if intervals[i][1] < r:
                    r = intervals[i][1]
                    l = intervals[i][0]
            
            else:
                r = intervals[i][1]
                l = intervals[i][0]
        return overlaps
                
