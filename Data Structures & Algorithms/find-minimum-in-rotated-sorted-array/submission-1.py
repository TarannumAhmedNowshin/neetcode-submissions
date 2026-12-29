class Solution:
    def findMin(self, nums: List[int]) -> int:
        l=0
        r=len(nums)-1 #6
        while l<r:
            mid=(l+r)//2 # 2 #3+6//2 = 4. #3+5//2 = 4
            print(nums[mid])
            if nums[mid]>nums[r]: # 5> 2
                
                l=mid+1 # 3
            else:
                r=mid# 1<2 r= 5
        
        return nums[l]
            