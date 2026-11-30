class Solution:
    def findMin(self, nums: List[int]) -> int:
        # [3,4,5,6,1,2]
        # [1,2,3,4,5,6]
        low, high = 0, len(nums) - 1
        while low < high:
            mid = low + (high - low) // 2
            if nums[mid] > nums[high]:
                # low is on right side
                low = mid + 1
            else:
                high = mid
        return nums[low]
