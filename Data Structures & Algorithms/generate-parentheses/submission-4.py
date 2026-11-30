class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        def backtrack(opens: int, closes: int, path: str) -> List[str]:
            # edge case checks
            if opens > n or closes > n or closes > opens:
                return
            # base case
            if opens == n and closes == n:
                return combinations.append(path)
            # recursive case
            backtrack(opens + 1, closes, path + '(')
            backtrack(opens, closes + 1, path + ')')

        combinations = []
        backtrack(0, 0, '')
        return combinations