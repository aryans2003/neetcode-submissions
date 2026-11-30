class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False
        stack = []
        end_chars = {')', '}', ']'}
        for char in s:
            if char not in end_chars:
                stack.append(char)
                continue
            print(stack)
            if not stack:
                return False
            print(stack)
            val = stack.pop()
            if val == '(' and char == ')':
                continue
            elif val == '[' and char == ']':
                continue
            elif val == '{' and char == '}':
                continue
            else:
                return False
        if stack:
            return False
        return True