class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_products = [1] * len(nums)
        prefix_product = 1
        for i in range(len(nums)):
            prefix_product *= nums[i]
            prefix_products[i] *= prefix_product
        print(prefix_products)

        suffix_products = [1] * len(nums)
        suffix_product = 1
        for i in range(len(nums) - 1, -1, -1):
            suffix_product *= nums[i]
            suffix_products[i] *= suffix_product
        print(suffix_products)

        result = [1] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                result[i] = suffix_products[i + 1]
            elif i == len(nums) - 1:
                result[i] = prefix_products[i-1]
            else:
                result[i] = prefix_products[i-1] * suffix_products[i + 1]
        return result
            