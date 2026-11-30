class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {'+', '-', '*', '/'}
        for token in tokens:
            if token not in operators:
                stack.append(token)
                continue
            operand1 = int(stack.pop())
            operand2 = int(stack.pop())
            if token == '+':
                stack.append(operand1 + operand2)
            elif token == '-':
                stack.append(operand2 - operand1)
            elif token == '*':
                stack.append(operand1 * operand2)
            else:
                stack.append(operand2 / operand1)
        return int(stack[-1])
