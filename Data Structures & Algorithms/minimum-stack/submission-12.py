class MinStack:

    def __init__(self):
        self.stack = []
        self.last_val = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.last_val:
            self.last_val.append(val)
        elif val <= self.last_val[-1]:
            self.last_val.append(val)

    def pop(self) -> None:
        temp = self.stack.pop()
        if temp == self.last_val[-1]:
            self.last_val.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.last_val[-1]