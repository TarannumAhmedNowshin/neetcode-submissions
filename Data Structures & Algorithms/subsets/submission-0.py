class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        subset=[]

        def recur(i):
            if i==len(nums):
                ans.append(subset.copy())
                return
            else:
                subset.append(nums[i]) # take the new number
                recur(i+1) # iterate through with that number
                subset.pop() # remove that number 
                recur(i+1) # call the next number
        recur(0)
        return ans


            