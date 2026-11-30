class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        left, right = 0, len(heights) - 1
        while(left < right):
            min_len = min(heights[left], heights[right])
            area = min_len * (right - left)
            if area > max_area:
                max_area = area
            if heights[left] <= heights[right]:
                left += 1
            elif heights[right] < heights[left]:
                right -= 1
        return max_area
