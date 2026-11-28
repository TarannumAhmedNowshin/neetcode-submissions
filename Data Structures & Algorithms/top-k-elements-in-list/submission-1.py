class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        from collections import Counter
        di={}
        count=0
        li=[]
        for i in nums:
            if i not in di:
                di[i]=1
            else:
                di[i]+=1
        
        sorted_di= dict(sorted(di.items(),key=lambda x:x[1], reverse=True))
        for i,j in sorted_di.items():
            if count<k:
                li.append(i)
                count+=1
        return li


        



