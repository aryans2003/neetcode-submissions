class MinStack:

    def __init__(self):
        self.stack = []
        self.trackMin = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.trackMin:
            self.trackMin.append(val)
        elif val <= self.trackMin[-1]:
            self.trackMin.append(val)

    def pop(self) -> None:
        temp = self.stack.pop()
        if temp == self.trackMin[-1]:
            self.trackMin.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        return self.trackMin[-1]
        
