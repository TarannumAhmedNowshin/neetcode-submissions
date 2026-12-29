class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        intervals.append(newInterval)
        intervals=sorted(intervals)
        ans=[intervals[0]]
        
        for i in intervals[1:]:
            if i[0] <= ans[-1][1]:
                ans[-1][1]=max(i[1],ans[-1][1])
            else:
                ans.append(i)
        return ans

                
