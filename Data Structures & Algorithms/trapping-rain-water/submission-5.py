class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = 0
        right_max = 0
        max_water = 0
        l, r = 0, len(height) - 1
        while l <= r:
            if left_max < right_max:
                left_max = max(left_max, height[l])
                curr_water = left_max - height[l]
                l += 1
            else:
                right_max = max(right_max, height[r])
                curr_water = right_max - height[r]
                r -= 1
            max_water += curr_water
        return max_water