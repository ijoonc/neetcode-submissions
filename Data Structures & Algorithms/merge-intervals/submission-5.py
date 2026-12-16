class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 1: return intervals

        intervals.sort()
        results = [intervals[0]]

        for i in range(1, len(intervals)):
            start, end = intervals[i]
            bStart, bEnd = results[-1]
            
            if start > bEnd:
                results.append(intervals[i])
            
            elif start <= bEnd:
                if end > bEnd: 
                    results[-1] = [bStart, end]            

        return results


 # [0, 4] [3, 5]