class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while(low <= high):
            print("Search range", nums[low:high+1])
            mid = low + (high - low) // 2
            if nums[mid] == target:
                return mid
            # [low, mid]
            elif nums[low] <= nums[mid]:
                # left side sorted
                # is target in left side?
                # [low,target,mid]
                if nums[low] <= target < nums[mid]:
                    # search left
                    high = mid - 1
                else:
                    # search right
                    low = mid + 1
            # [mid, high]
            elif nums[mid] < nums[high]:
                # right side sorted
                # is target in right side?
                # [mid,target,high]
                if nums[mid] < target <= nums[high]:
                    # search right
                    low = mid + 1
                else:
                    # search left
                    high = mid - 1
        return -1