class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        removals =0
        prevEnd = intervals[0][1]
        

        for curr in intervals[1:]:
            

            if curr[0] >= prevEnd:
                 # nooverlap
                 prevEnd = curr[1]

            else:
                # overlap
                prevEnd = min(curr[1],prevEnd)
                removals += 1
        return removals




        