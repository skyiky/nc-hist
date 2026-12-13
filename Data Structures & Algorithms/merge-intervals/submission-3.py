class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        intervals.sort()

        merged = [intervals[0]]
        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged

    def mergeSweepLine(self, intervals: List[List[int]]) -> List[List[int]]:
        events = []
        for start, end in intervals:
            events.append((start, 1))
            events.append((end, -1))
        
        events.sort(key=lambda e: (e[0], -e[1]))

        merged = []
        load = 0
        block_start = 0

        for time, delta in events:
            if load == 0:
                block_start = time

            load += delta
            
            if load == 0:
                merged.append([block_start, time])

        return merged

