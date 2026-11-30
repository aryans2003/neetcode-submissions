class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [3,4,5,6,1,2]
        # [1,2,3,4,5,6]
        low, high = 0, len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] >= nums[low]:
                # left side sorted
                if nums[low] <= target <= nums[mid]:
                    # target is in left side
                    high = mid - 1
                else:
                    low = mid + 1
            else:
                # right side sorted
                if nums[mid] <= target <= nums[high]:
                    # target is in right side
                    low = mid + 1
                else:
                    high = mid - 1
        return -1
