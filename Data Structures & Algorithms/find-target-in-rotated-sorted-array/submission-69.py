class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while(low <= high):
            mid = low + (high - low) // 2
            if nums[mid] == target:
                return mid
            # [low, mid]
            elif nums[low] <= nums[mid]:
                # [low, target, mid]
                if nums[low] <= target < nums[mid]:
                    # search left
                    high = mid - 1
                else:
                    low = mid + 1
            # [mid, high]
            elif nums[mid] < nums[high]:
                # [mid, target, high]
                if nums[mid] < target <= nums[high]:
                    low = mid + 1
                else:
                    high = mid - 1
        return -1