class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_area = 0
        curr_area = 0
        while l < r:
            curr_area = min(heights[l], heights[r]) * (r - l)
            max_area = max(max_area, curr_area)# set the max to current
            # width always gets smaller as you nove inward
            # so only way to increase area is getting a taller bar
            # keeping the shorter bar cannot improve the area
            # replace it with a chance to get a larger bar
            # same with both sides so it maximizes the tallest length across both sides
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1 # to prevent infinite loop. move one of the pointers (in this case, i chose r)
            # area formula: length * width
            # length is given by the minimum of left and right pointers (can't have uneven container)
            # and width is given by the right pointer - the left indices
        return max_area
            

            