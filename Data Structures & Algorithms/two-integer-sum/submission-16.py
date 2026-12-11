class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        freq = {}

        for i, num in enumerate(nums):

            key = target - num

            if key in freq:

                return [freq[key], i]

            else:

                freq[num] = i

        return []