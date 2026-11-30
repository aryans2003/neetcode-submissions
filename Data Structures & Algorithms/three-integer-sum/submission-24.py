class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = (i + 1), len(nums) - 1
            while l < r:
                two_sum = nums[l] + nums[r]
                if two_sum + nums[i] == 0:
                    output.append([nums[l], nums[r], nums[i]])
                    while l < r and nums[l] == nums[l + 1]:
                        l += 1
                    while r > l and r < len(nums) - 1 and nums[r] == nums[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
                elif two_sum + nums[i] > 0:
                    r -= 1
                else:
                    l += 1
        return output