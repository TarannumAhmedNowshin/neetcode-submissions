class Solution:
    def jump(self, nums: List[int]) -> int:
        total=0
        goal=len(nums)-1
        last_index_to_explore=0
        cover=0

        if len(nums)==1:
            return total

        for i in range(len(nums)):
            cover=max(cover, nums[i]+i)

            if i== last_index_to_explore:
                last_index_to_explore= cover
                total+=1
                
                if cover==goal:
                    return total
        return total
                




