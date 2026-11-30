class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products = [1] * len(nums)
        for i, num in enumerate(nums):
            if i == 0:
                products[i] = num
            else:
                products[i] = num * products[i - 1]
        products2 = [1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            if i == (len(nums) - 1):
                products2[i] = nums[i]
            else:
                products2[i] = nums[i] * products2[i + 1]
        output = [1] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                output[i] = products2[i + 1]
            elif i == len(nums) - 1:
                output[i] = products[i - 1]
            else:
                output[i] = products[i - 1] * products2[i + 1]
        return output