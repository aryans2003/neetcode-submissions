class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # temperatures = [30, 38, 30, 36, 35, 40, 28]
        # return result[i] = # of days after ith day before a warmer temperature
        # appears on a future day, if there is none then set result[i] to 0
        # 30 --> 38, 1 day
        # 38 --> 40, 4 days
        # etc....

        # so let's get the stack to hold indices instead of temperatures
        result = [0] * len(temperatures)
        # [0, 0, 0, 0, 0, 0]

        stack = []
        
        # start w/ 30
        for idx, temperature in enumerate(temperatures):
            while stack and temperatures[idx] > temperatures[stack[-1]]:
                prev = stack.pop()
                result[prev] = idx - prev
            stack.append(idx)

        return result