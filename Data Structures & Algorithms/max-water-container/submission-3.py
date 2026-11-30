class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max_area = 0
        while(left < right):
            print("Search range", heights[left:right + 1])
            print("heights[left]", heights[left])
            print("heights[right]", heights[right])
            print("right", right)
            print("left", left)
            max_area = max(max_area, (min(heights[left], heights[right]) * (right - left)))
            print("Max area", max_area)
            if heights[left] < heights[right]:
                print("Moving left")
                left += 1
            else:
                print("Moving right")
                right -= 1
        return max_area
            