class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort()
        result = []
        for i in range(len(intervals)):
            if result:
                lastInterval = result[-1]
                interval = intervals[i]
                if lastInterval[1] >= interval[0]:
                    result.pop()
                    mergeInterval = [min(lastInterval[0],interval[0]),max(lastInterval[1],interval[1])]
                    result.append(mergeInterval)
                else:
                    result.append(intervals[i])
            else:
                result.append(intervals[i])
        
        return result
                

        