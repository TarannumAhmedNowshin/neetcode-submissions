class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        
        l=0
        r= len(numbers)-1

        while l< r :
            need = numbers[l]+numbers[r]

            if need==target:
                return [l+1,r+1]
            elif need> target:
                r-=1
            else: 
                l+=1
            


