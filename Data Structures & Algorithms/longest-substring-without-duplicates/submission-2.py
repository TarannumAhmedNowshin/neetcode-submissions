class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        start=0
        ans=0
        sett=set()

        for i in range(len(s)):
            while s[i] in sett:
                sett.remove(s[start])
                start+=1

            sett.add(s[i])
            ans=max(ans,i-start+1)
        return ans


