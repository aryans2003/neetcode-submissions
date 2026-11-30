class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while(low < high):
            mid = low + (high - low) // 2
            if(nums[mid] > nums[high]):
                # low is in the right side
                low = mid + 1
            else:
                high = mid
        return nums[low]