class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []  # will store indices, not temps
        result = [0] * len(temperatures)
        
        for i in range(len(temperatures) - 1, -1, -1):
            # Pop all days that are not warmer
            while stack and temperatures[i] >= temperatures[stack[-1]]:
                stack.pop()
            
            # If there's a warmer day in the future, compute distance
            if stack:
                result[i] = stack[-1] - i
            
            # Push current day index
            stack.append(i)
        
        return result