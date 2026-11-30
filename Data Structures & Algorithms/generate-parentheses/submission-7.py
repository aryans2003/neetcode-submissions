class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        def backtrack(opens, closes, path):
            if opens > n or closes > n or closes > opens:
                return path
            if opens == n and closes == n:
                combinations.append(path)
            backtrack(opens + 1, closes, path + "(")
            backtrack(opens, closes + 1, path + ")")
        combinations = []
        backtrack(0, 0, '')
        return combinations