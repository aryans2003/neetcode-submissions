class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        def backtrack(opens: int, closes: int, path: str) -> List[str]:
            if opens > n or closes > n or closes > opens:
                return
            if opens == n and closes == n:
                combinations.append(path)
            backtrack(opens + 1, closes, path + '(')
            backtrack(opens, closes + 1, path + ')')
        combinations = []
        backtrack(0, 0, '')
        return combinations