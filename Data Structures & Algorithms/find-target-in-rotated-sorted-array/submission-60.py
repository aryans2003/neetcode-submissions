class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        while(low <= high):
            mid = low + (high - low) // 2
            print(nums[low:high])
            if nums[mid] == target:
                return mid
            # [low, mid]
            elif nums[low] <= nums[mid]:
                print("Left side sorted")
                # left side sorted
                # find which side target is in
                if nums[low] <= target <= nums[mid]:
                    # in left side
                    high = mid - 1
                else:
                    low = mid + 1
            # [mid, high]
            elif nums[high] > nums[mid]:
                print("right side sorted")
                # right side is sorted
                # find which side target is in
                if nums[mid] <= target <= nums[high]:
                    # on right side
                    low = mid + 1
                else:
                    high = mid - 1
        return -1