class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # [30,38,30,36,35,40,28]
        # [1,4,1,2,1,0,0]

        stack = []
        output = [0] * len(temperatures)
        for i in range(len(temperatures) -1, -1, -1):
            if not stack:
                stack.append(i)
                continue
            print("Temp", temperatures[i])
            print("Top of stack", temperatures[stack[-1]])
            while stack and temperatures[i] >= temperatures[stack[-1]]:
                print("Temp is >= top of stack")
                stack.pop()
                print("Stack after popping", stack)
            if stack:
                output[i] = stack[-1] - i
            stack.append(i)
            print("Output[i]", output[i])
            print("Stack after appending", stack)
        return output
            