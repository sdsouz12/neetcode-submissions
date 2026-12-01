"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        intervals.sort(key=lambda interval :interval.start)
        heap = []
        heapq.heappush(heap,intervals[0].end)

        for curr in intervals[1:]:
            if heap and curr.start >= heap[0]:
                heapq.heappop(heap)
            heapq.heappush(heap,curr.end)
        
        return len(heap)

            




        