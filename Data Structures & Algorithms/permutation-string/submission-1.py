class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False

        news1=[0]*26
        news2=[0]*26

        for i in s1:
            news1[ord(i)-97]+=1

        for j in range(len(s1)):
            news2[ord(s2[j])-97]+=1

        if news1==news2:
            return True

        for i in range(len(s1),len(s2)):
            news2[ord(s2[i])-97]+=1
            news2[ord(s2[i-len(s1)])-97] -= 1
            if news1 == news2:
                return True
        return False



            
