class Solution:
    def trap(self, height: List[int]) -> int:
        # formula for trapped water at index i
        # is min(height[l], height[r]) - height[i]
        i = 1 # start at index 1
        max_left = 0
        max_right = 0
        trapped_water = 0
        while (i < len(height) - 1): # loop from index 1 to 2nd to last elem
            # compute max(height[0 to i-1]), using index slicing
            max_left = max(height[:i])
            # compute max(height[i+1 to end]), using index slicing
            max_right = max(height[i+1:])
            # calculate and aggregate trapped_water
            # add check for 0
            trapped_water += max(0, (min(max_left, max_right) - height[i]))
            i += 1 # increment i to next position
        return trapped_water # return sum

