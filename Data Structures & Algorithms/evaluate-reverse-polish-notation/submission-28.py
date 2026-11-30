class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = {'+', '-', '/', '*'}
        stack = []
        for token in tokens:
            if token not in operands:
                stack.append(token)
                continue
            operand1 = int(stack.pop())
            operand2 = int(stack.pop())
            if token == '+':
                stack.append(operand1 + operand2)
            if token == '-':
                stack.append(operand2 - operand1)
            if token == '*':
                stack.append(operand1 * operand2)
            if token == '/':
                stack.append(int(operand2 / operand1))
        return int(stack[-1])
