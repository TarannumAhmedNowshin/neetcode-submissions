class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        di={}
        for i in range(len(nums)):
            need= target-nums[i]
            if need in di:
                return [di[need],i]
            di[nums[i]]=i
        return -1
            

            


        
            



        
        


