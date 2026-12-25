"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        import heapq

        if not intervals:
            return 0

        intervals.sort(key=lambda i: i.start)

        heap = []

        for i in intervals:

            # Check if a room is available
            if heap and heap[0] <= i.start:
                heapq.heappop(heap)

            # Assign a room to the current meeting
            heapq.heappush(heap, i.end)

        return len(heap)

