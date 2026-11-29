class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        intervals=sorted(intervals)
        ini_start=intervals[0][0]
        ini_end=intervals[0][1]
        ans=[]


        for i in range(1,len(intervals)):
            if intervals[i][0]<=ini_end:
                ini_end=max(ini_end, intervals[i][1])
                
            else:
                ans.append([ini_start,ini_end])
                ini_start = intervals[i][0]
                ini_end = intervals[i][1]

        ans.append([ini_start,ini_end])
        return ans
            
            
            
                




        

            
        
            
            
            
            