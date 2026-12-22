class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        i = 0
        while len(intervals) > 1 and i + 1 < len(intervals):
            first, second = intervals[i], intervals[i + 1]
            if first[1] >= second[0]:
                newInterval = [min(first[0], second[0]), max(first[1], second[1])]
                intervals.pop(i)
                intervals.pop(i)
                intervals.insert(i, newInterval)
            else:
                i += 1 
        return intervals