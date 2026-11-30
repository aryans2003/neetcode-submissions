class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {'+', '*', '/', '-'}
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
                print(stack)
            else:
                operand1 = stack.pop()
                operand2 = stack.pop()
                if token == '+':
                    stack.append(operand1 + operand2)
                elif token == '-':
                    stack.append(operand2 - operand1)
                elif token == '/':
                    stack.append(int(operand2 / operand1))
                else:
                    stack.append(operand1 * operand2)
        return stack[-1]
            