class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while(low < high):
            print(nums[low:high+1])
            mid = low + (high - low) // 2
            if nums[mid] < nums[high]:
                print("Here1")
                # right side is sorted
                high = mid
                print(low)
                print(high)
            elif nums[mid] > nums[high]:
                print("Here2")
                # left side is sorted
                low = mid + 1
                print(low)
                print(high)
        return nums[low]