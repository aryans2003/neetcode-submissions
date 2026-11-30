class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while(low < high):
            print(nums[low:high+1])
            mid = low + (high - low) // 2
            # left side sorted
            if nums[mid] >= nums[high]:
                # search left
                low = mid + 1
            # right side sorted
            if nums[mid] < nums[high]:
                high = mid
        return nums[low]
