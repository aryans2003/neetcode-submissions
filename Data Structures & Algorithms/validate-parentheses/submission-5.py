class Solution:
    def isValid(self, s: str) -> bool:
        stack = [] # use a stack to store characters
        length = len(s)
        for i in range(len(s)): # iterate thru string by index
            # if the bracket is an opening bracket...
            if s[i] == '(' or s[i] == '{' or s[i] == '[':
                stack.append(s[i]) # push it onto the stack
            # check if stack is empty before peeking
            elif len(stack) == 0:
                return False
            # if the bracket is a closing type
            # we check for the corresponding bracket
            # which must be a the TOP of the stack
            elif s[i] == ')':
                if stack[-1] == '(':
                    stack.pop()
                else:
                    return False
            elif s[i] == '}': 
                if stack[-1] == '{':
                    stack.pop()
                else:
                    return False
            elif s[i] == ']':
                if stack[-1] == '[':
                    stack.pop()
                else:
                    return False
        return len(stack) == 0 # if all pushed were popped

        