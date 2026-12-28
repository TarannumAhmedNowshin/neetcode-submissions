class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        sett=list(set(nums))
        
        if len(nums)!=len(sett):
            return True
        return False


        
        