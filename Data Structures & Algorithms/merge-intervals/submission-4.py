class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i : i[0])
        res = [intervals[0]]


        for i in range(1, len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]

            lastEnd = res[-1][1]

            if lastEnd >= start:
                res[-1][1] = max(lastEnd, end)
            else:
                res.append([start, end])
        return res

