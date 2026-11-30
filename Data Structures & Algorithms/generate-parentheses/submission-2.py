class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        def backtrack(l: int, r: int, path: str) -> List[str]:
            if l > n or r > n or r > l:
                return
            if l == n and r == n:
                return combinations.append(path)
            
            backtrack(l + 1, r, path + '(')
            backtrack(l, r + 1, path + ')')
        combinations = []
        backtrack(0, 0, '')
        return combinations
