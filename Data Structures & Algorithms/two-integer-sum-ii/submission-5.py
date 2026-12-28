class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        di={}
        for i,j in enumerate(numbers):
            need=target-j
            if need in di:
                return [di[need],i+1]
            di[j]=i+1

