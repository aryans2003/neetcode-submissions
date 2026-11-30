class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while (low < high):
            mid = low + (high - low) // 2
            if nums[mid] >= nums[high]:
                # right side is sorted
                low = mid + 1
            elif nums[mid] < nums[high]:
                # left side is sorted
                high = mid
        print(low)
        print(high)
        return nums[low]