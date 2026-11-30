class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # [7,1,7,2,2,4]
        # min of the height within that range
        # when you find a new max, you cant build the area
        max_area = 0
        stack = []
        heights.append(0)
        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                intermediate_idx = stack.pop()
                if stack:
                    height = heights[intermediate_idx]
                    width = (i - stack[-1] - 1)
                else:
                    width = i
                curr_area = width * heights[intermediate_idx]
                max_area = max(max_area, curr_area)
            stack.append(i)
        return max_area