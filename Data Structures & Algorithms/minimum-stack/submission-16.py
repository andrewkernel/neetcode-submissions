class MinStack:

    def __init__(self):
        self.stack = []
        self.tmp = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.tmp:
            self.tmp.append(val)
        elif val < self.tmp[-1]:
            self.tmp.append(val)
        else:
            self.tmp.append(self.tmp[-1])
    def pop(self) -> None:
        self.stack.pop()
        self.tmp.pop()
        
    def top(self) -> int:
        return self.stack[-1]
        
    def getMin(self) -> int:
        return self.tmp[-1]
       
