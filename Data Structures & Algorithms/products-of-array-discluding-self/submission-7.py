class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_products = [1] * len(nums)
        curr_product1 = 1
        for i in range(0, len(nums), 1):
            curr_product1 *= nums[i]
            prefix_products[i] = curr_product1
        suffix_products = [1] * len(nums)
        curr_product2 = 1
        result = [1] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            curr_product2 *= nums[i]
            suffix_products[i] = curr_product2
        for i in range(len(result)):
            if i == 0:
                result[i] = 1 * suffix_products[i + 1]
            elif i == len(result) - 1:
                result[i] = prefix_products[i - 1] * 1
            else:
                result[i] = prefix_products[i - 1] * suffix_products[i + 1]
        print(prefix_products)
        print(suffix_products)
        print(result)
        return result