class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while low < high:
            mid = low + (high - low) // 2
            if nums[mid] >= nums[high]:
                # mid on right side
                low = mid + 1
            else:
                # min on left side
                high = mid
        return nums[low]