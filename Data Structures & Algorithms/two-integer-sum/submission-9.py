class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash = {}
        for i, num in enumerate(nums):
            if (target - num) in hash:
                return [hash[target - num], i]
            else:
                hash[num] = i
        print(hash)
        return False
            
        