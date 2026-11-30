class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brackets = {')', '}', ']'}
        for char in s:
            if char not in brackets:
                stack.append(char)
                continue
            print("Stack before pop", stack)
            if not stack:
                return False
            temp = stack.pop()
            print("Stack after pop", stack)
            if temp == '(' and char == ')':
                continue
            elif temp == '[' and char == ']':
                continue
            elif temp == '{' and char == '}':
                continue
            else:
                return False
        print("Stack at end", stack)
        if stack:
            return False
        return True