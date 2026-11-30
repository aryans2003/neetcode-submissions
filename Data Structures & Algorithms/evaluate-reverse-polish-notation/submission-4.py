class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            # if we check isalnum, we skip negative numbers
            if token not in {'+', '-', '*', '/'}:
                stack.append(int(token))
            else:
                firstElem = int(stack.pop(-1))
                secondElem = int(stack.pop(-1))
                if token == '+':
                    stack.append(firstElem + secondElem)
                elif token == '-':
                    stack.append(secondElem - firstElem)
                elif token == '*':
                    stack.append(firstElem * secondElem)
                elif token == '/':
                    # truncate division towards zero with int()
                    stack.append(int(secondElem / firstElem)) 
        return stack[-1]