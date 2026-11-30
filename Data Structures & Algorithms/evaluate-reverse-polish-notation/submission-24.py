class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {'+', '-', '*', '/'}
        stack = []
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                v1 = stack.pop()
                v2 = stack.pop()
                if token == '+':
                    stack.append(v2 + v1)
                elif token == '-':
                    stack.append(v2 - v1)
                elif token == '/':
                    stack.append(int(v2 / v1))
                else:
                    stack.append(v2 * v1)
        return stack[-1]