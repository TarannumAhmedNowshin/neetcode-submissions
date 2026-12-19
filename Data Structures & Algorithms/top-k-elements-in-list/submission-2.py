class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        di={}
        for i in range(len(nums)):
            if nums[i] not in di:
                di[nums[i]]=1
            else:
                di[nums[i]]+=1
        di=sorted(di.items(), key= lambda x:x[1], reverse=True)

        return list(key for key,value in di[0:k])


        

