class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = [] # to hold parantheses
        result = [] # list of valid parantheses

        # backtracking
        def backtrack(open_count, closed_count):
            # base case
            # valid if open == closed == n
            # in this scope, 'n' does not need to be passed in
            if (open_count == closed_count == n):
                result.append("".join(stack))
                return
        # only add open parantheses if open < n
            if open_count < n:
                stack.append("(")
                backtrack(open_count + 1, closed_count)
                stack.pop() # update stack, pop char added
        # only add a closing parantheses if closed < open
            if closed_count < open_count:
                stack.append(")")
                backtrack(open_count, closed_count + 1)
                stack.pop() # update stack, pop char added

        backtrack(0, 0) # since stack, result are empty at beginning, call it w/ 0 open and 0 close
        return result
        
