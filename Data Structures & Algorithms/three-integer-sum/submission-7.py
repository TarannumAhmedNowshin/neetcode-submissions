class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums=sorted(nums)
        print(nums)
        di={}
        
        for i in range(len(nums)-2):
            l=i+1
            r=len(nums)-1

            if i>0 and nums[i]==nums[i-1]:
                continue
            
            while l<r:
                total=nums[l]+nums[i]+nums[r]
                if total==0:
                    di[nums[i],nums[l],nums[r]]=1
                    l+=1
                    r-=1
                
                elif total>0:
                    r-=1
                else :
                    l+=1
        
        return [list(i) for i in di.keys()]
            

