class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        di={}

        for i in nums:
            if i not in di:
                di[i]=1
            else:
                di[i]+=1
        for i,x in di.items():
            if x>1:
                return True
        
        return False