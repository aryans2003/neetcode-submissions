class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_area = ( min(heights[l], heights[r]) * (r - l) )
        while l <= r:
            if heights[l] < heights[r]:
                l += 1
            elif heights[r] <= heights[l]:
                r -= 1
            max_area = max(max_area, ( min(heights[l], heights[r]) * (r - l) ))
        return max_area