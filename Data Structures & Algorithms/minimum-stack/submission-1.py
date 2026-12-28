class MinStack:

    def __init__(self):
        self.stack=[]
        self.ministack=[]

    def push(self, val: int) -> None:
        self.stack.append(val)

        if self.ministack==[]:
            self.ministack.append(val)
        else: 
            self.ministack.append(min(val, self.ministack[-1]))

    def pop(self) -> None:
        self.ministack.pop()
        self.stack.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:

        return self.ministack[-1]
        
