class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        for i in range(len(temperatures) - 1, -1, -1):
            idx = 0
            while stack and (temperatures[i] >= temperatures[stack[-1]]):
                stack.pop()
            if stack:
                len_diff = stack[-1] - i
                result[i] = len_diff
            else:
                result[i] = 0
            stack.append(i)
        return result