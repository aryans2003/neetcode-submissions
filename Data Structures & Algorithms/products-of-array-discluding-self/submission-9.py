class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_product = 1
        prefixes = [1] * len(nums)
        for i, num in enumerate(nums):
            prefix_product *= num
            prefixes[i] = prefix_product
        print(prefixes)
        suffix_product = 1
        suffixes = [1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            suffix_product *= nums[i]
            suffixes[i] = suffix_product
        result = [1] * len(nums)
        for i, num in enumerate(nums):
            if i == 0:
                result[i] = 1 * suffixes[i+1]
            elif i == len(nums) - 1:
                result[i] = prefixes[i - 1] * 1
            else:
                result[i] = prefixes[i - 1] * suffixes[i + 1]
        return result