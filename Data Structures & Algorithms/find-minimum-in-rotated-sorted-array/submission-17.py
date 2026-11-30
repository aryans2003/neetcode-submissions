class Solution:
    def findMin(self, nums: List[int]) -> int:
        # [3,4,5,6,1,2]
        # [5,6,1,2]
        # [6,1,2]
        # [1,2]
        low, high = 0, len(nums) - 1
        while low < high:
            mid = low + (high - low) // 2
            #print("Nums mid", nums[mid])
            if nums[mid] > nums[high]:
                #print("set low to mid")
                low = mid + 1
            elif nums[mid] <= nums[high]:
                #print("set high to mid - 1")
                high = mid
        return nums[low]
            