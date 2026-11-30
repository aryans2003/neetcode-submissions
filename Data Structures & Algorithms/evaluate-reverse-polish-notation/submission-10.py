class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = {'/', '+', '*', '-'}
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                print(stack)
                int1 = stack.pop()
                int2 = stack.pop()
                if token == "+":
                    stack.append(int1 + int2)
                elif token == "-":
                    stack.append(int2 - int1)
                elif token == "*":
                    stack.append(int1 * int2)
                elif token == "/":
                    stack.append(int(int2 / int1))
        return stack[-1]