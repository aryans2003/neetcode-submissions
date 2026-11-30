class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 2, 8, 48]
        # [48,48,24,6]
        prefixes = [1] * len(nums)
        prefixes[0] = nums[0]
        for i in range(len(prefixes)):
            prefixes[i] = prefixes[i - 1] * nums[i]
        suffixes = [1] * len(nums)
        suffixes[len(nums) - 1] = nums[len(nums) - 1]
        for i in range(len(nums) - 2, -1, -1):
            suffixes[i] = suffixes[i + 1] * nums[i]
        output = []
        for i, num in enumerate(nums):
            if i == 0:
                output.append(suffixes[i + 1])
            elif i == len(nums) - 1:
                output.append(prefixes[i - 1])
            else:
                output.append(prefixes[i - 1] * suffixes[i + 1])
        return output