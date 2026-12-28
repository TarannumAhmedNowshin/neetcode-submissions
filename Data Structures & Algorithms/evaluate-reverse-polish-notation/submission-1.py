class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops=["+","-","*","/"]
        stack=[]

        for i in tokens:
            if i not in ops:
                stack.append(int(i))
            elif i in ops:
                a=stack.pop()
                b=stack.pop()
                if i =="+":
                    ans=a + b
                elif i=='-':
                    ans=b - a
                elif i=="*":
                    ans=a * b
                else:
                    ans=int(b/a)
                stack.append(ans)
        return stack[-1]

                
