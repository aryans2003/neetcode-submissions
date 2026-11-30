class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max_area = min(heights[left], heights[right]) * (right - left)
        while left <= right:
            if(heights[left] < heights[right]):
                left += 1
                max_area = max(max_area, min(heights[left], heights[right]) * (right - left))
            if(heights[left] >= heights[right]):
                right -= 1
                max_area = max(max_area, min(heights[left], heights[right]) * (right - left))
            max_area = max(max_area, min(heights[left], heights[right]) * (right - left))
        return max_area