class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while(low < high):
            mid = low + (high - low) // 2
            # if nums[mid] > nums[high]
            # min is in right half (excluding mid)
            if nums[mid] > nums[high]:
                low = mid + 1
            # if nums[mid] < nums[high]
            # min is in left half or could be min itself
            # right half is sorted
            else:
                high = mid
        return nums[low]
            
