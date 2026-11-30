class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0] * len(temperatures)
        for i in range(len(temperatures) - 1, -1, -1):
            if i == len(temperatures) - 1:
                stack.append(i)
                continue
            while stack and temperatures[i] >= temperatures[stack[-1]]:
                stack.pop()
            if stack:
                output[i] = stack[-1] - i
            stack.append(i)
        return output
            