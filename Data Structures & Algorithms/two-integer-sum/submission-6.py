class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create 1 hash map whose value is the difference
        # and whose key is the iterable value
        twoSum_dict = {}
        for i, num in enumerate(nums):
            if num in twoSum_dict:
                return [twoSum_dict[num], i]
            else:
                twoSum_dict[target - num] = i