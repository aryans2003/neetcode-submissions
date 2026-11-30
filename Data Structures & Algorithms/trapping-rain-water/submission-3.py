class Solution:
    def trap(self, height: List[int]) -> int:
        """
        How can we determine the amount of water that can be trapped 
        at a specific position in the array? Perhaps looking at 
        the image might help clarify.

        height = min(left_max, right_max) - height[i]
        if height < 0, return 0
        """
        l, r = 0, len(height) - 1
        left_max = 0
        right_max = 0
        max_water = 0
        while l <= r:
            if left_max <= right_max:
                curr_height = left_max - height[l]
                left_max = max(left_max, height[l])
                l += 1
            else:
                curr_height = right_max - height[r]
                right_max = max(right_max, height[r])
                r -= 1
            if curr_height > 0:
                max_water += curr_height
        return max_water
