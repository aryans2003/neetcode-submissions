class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        while(low < high):
            print("Search range is", nums[low:high+1])
            mid = low + (high - low) // 2
            print("Nums[mid]", nums[mid])
            print("Nums[low]", nums[low])
            print("Nums[high]", nums[high])
            if nums[mid] > nums[high]:
                print("Nums[mid] > nums[high]")
                low = mid + 1
            else:
                print("nums[mid] is not > nums[high]")
                high = mid
        return nums[low]
