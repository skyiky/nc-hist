"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0

        # Advance the clock meeting-by-meeting in start-time order
        intervals.sort(key=lambda x: x.start)

        end_times = []

        for interval in intervals:
            if end_times and end_times[0] <= interval.start:
                heapq.heappop(end_times)
            
            heapq.heappush(end_times, interval.end)
        
        return len(end_times)



    def minMeetingRoomsSweepLine(self, intervals: List[Interval]) -> int:
        events = []
        for interval in intervals:
            events.append((interval.start, 1))
            events.append((interval.end, -1))

        events.sort()

        active = 0
        max_rooms = 0
        for _, delta in events:
            active += delta
            max_rooms = max(max_rooms, active)

        return max_rooms