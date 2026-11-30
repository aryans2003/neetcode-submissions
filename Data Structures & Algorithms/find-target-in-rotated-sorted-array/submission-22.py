class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Givens: array of length n -- originally sorted in ascending order
        # int target

        # Return: index of target within nums, -1 if not prsent

        # O(log n) / binary search time

        # [3,4,5,6,1,2], target = 1
        # mid > high, high < low, target within right side
        # [3,5,6,0,1,2], target = 4
        # mid > high, high < low, target not found
        # mid > < high

        # [1, 2, 3, 4, 5], target in 5

        low, high = 0, len(nums) - 1
        while(low <= high):
            mid = low + (high - low) // 2
            if(nums[mid] == target):
                return mid
            # check if left side sorted, mid >= low nums
            if(nums[low] <= nums[mid]):
                # if so, check if target is within left side...
                # this would mean target is within low and mid
                if nums[low] <= target < nums[mid]:
                    high = mid - 1 # shift window to left side only
                else: # must be right side
                    low = mid + 1 # shift window to right side only
            else: # right side sorted
                # check if target within left side (between mid and high)
                if nums[mid] < target <= nums[high]:
                    low = mid + 1 # shift window to left side only
                else:
                    high = mid - 1 # shift window to right side only   
        return -1 # nothing found