class MinStack:

    def __init__(self):
        self.stack = []
        self.minElemStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minElemStack or val <= self.minElemStack[-1]:
            self.minElemStack.append(val)

    def pop(self) -> None:
        poppedElem = self.stack.pop(-1)
        if poppedElem == self.minElemStack[-1]:
            self.minElemStack.pop(-1)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minElemStack[-1]
