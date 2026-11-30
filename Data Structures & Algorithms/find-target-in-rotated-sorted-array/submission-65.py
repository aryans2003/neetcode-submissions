class Solution:
    def search(self, arr: List[int], target: int) -> int:
        low, high = 0, len(arr) - 1
        while(low <= high):
            mid = low + (high - low) // 2
            if arr[mid] == target:
                return mid
            # [left, mid]
            elif arr[low] <= arr[mid]:
                # left side is sorted
                if arr[low] <= target < arr[mid]:
                    # target is on left side
                    high = mid - 1
                else:
                    low = mid + 1
            # [mid, high]
            elif arr[high] > arr[mid]:
                # right side is sorted
                if arr[mid] < target <= arr[high]:
                    # target is on right side
                    low = mid + 1
                else:
                    high = mid - 1
        return -1