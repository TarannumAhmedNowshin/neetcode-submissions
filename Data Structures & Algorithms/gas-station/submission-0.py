class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        balance=0
        ans=0
        if sum(gas)<sum(cost):
            return -1
        else:
            for i in range(len(gas)):
                balance+=gas[i]-cost[i]
                if balance<0:
                    balance=0
                    ans=i+1
        return ans

