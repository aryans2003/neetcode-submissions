class MinStack:

    def __init__(self):
        self.stack = []
        self.min_elem = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_elem:
            self.min_elem.append(val)
        elif self.min_elem[-1] >= val:
            self.min_elem.append(val)

    def pop(self) -> None:
        popped_elem = self.stack.pop()
        if popped_elem == self.min_elem[-1]:
            self.min_elem.pop()

    def top(self) -> int:
        return self.stack[-1]
        
    def getMin(self) -> int:
        return self.min_elem[-1]
        
