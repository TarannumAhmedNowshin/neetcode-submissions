class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        a=set(numbers)
        ans=[]

        for i in range(len(numbers)):
            need= target-numbers[i]
            if need in a:
                ans.append(i+1)
                ans.append(numbers.index(need,i+1)+1)
                return ans

        return ans
        
