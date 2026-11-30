class Solution:
    def findMin(self, nums: List[int]) -> int:
        # [3,4,5,6,1,2]
        # [1,2,3,4,5,6]
        l, r = 0, len(nums) - 1
        while l < r:
            mid = l + (r - l) // 2
            if nums[mid] >= nums[r]:
                l = mid + 1
            else:
                r = mid
        return nums[l]
