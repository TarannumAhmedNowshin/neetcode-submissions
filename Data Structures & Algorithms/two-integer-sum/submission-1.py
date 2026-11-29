class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        di={}
        ans=[]
        for i in range(len(nums)):
            need=target-nums[i]
            
            if need in di:
                ans.append(di[need])
                ans.append(i)
            else:
                di[nums[i]]=i
        return ans


            


        
            



        
        


