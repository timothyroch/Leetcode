class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        if len(intervals)<=1:
            return intervals
        intervals.sort()

        res = []
        i = 0
        while i<(len(intervals)):
            in1 = intervals[i]
            start, end = in1[0], in1[1]
            for j in range(i+1, len(intervals)):
                in2 = intervals[j]
                s2, l2= in2[0], in2[1]
                if s2<=end:
                    end = max(l2, end)
                    i=j
                else:
                    break
            i+=1
            res.append([start, end])
                
        return res
