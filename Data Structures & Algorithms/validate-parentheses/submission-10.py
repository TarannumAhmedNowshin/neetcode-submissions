class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        if len(s)%2!=0:
            return False

        for i in range(len(s)):
            if s[i] in ["(","{","["]:
                stack.append(s[i])
            else:
                if stack ==[]:
                    return False  
                
                if s[i]==')' and stack[-1]=="(":
                    stack.pop()
                elif s[i]=='}' and stack[-1]=="{":
                    stack.pop()
                elif s[i]=="]" and stack[-1] =="[":
                    stack.pop()
                else:
                    return False
        
        return len(stack)==0
        
        
        






  








        


