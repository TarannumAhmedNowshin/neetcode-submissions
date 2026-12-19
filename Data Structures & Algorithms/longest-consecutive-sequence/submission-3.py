class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=sorted(set(nums))
        if nums==[]:
            return 0

        # [2,3,4,5,10,20]
        count=1
        maxx=1

        for i in range(len(nums)-1):
            if nums[i]+1 == nums[i+1]:
                count+=1
            else:
                count=1
            maxx=max(count,maxx)
        return maxx


