class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            if nums[i] not in hashmap:
                diff = target - nums[i]
                hashmap[diff] = i
            else:
                return [hashmap[nums[i]], i]
        