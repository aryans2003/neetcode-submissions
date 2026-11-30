class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False
        tokens = {')', '}', ']'}
        stack = []
        for char in s:
            if char not in tokens:
                stack.append(char)
                continue
            if not stack:
                print("Should get here")
                return False
            print(stack)
            temp = stack.pop()
            print(temp)
            if temp == '(' and char == ')':
                continue
            elif temp == '{' and char == '}':
                continue
            elif temp == '[' and char == ']':
                continue
            else:
                return False
        if stack:
            return False
        return True