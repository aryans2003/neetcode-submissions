class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        targets = {}
        for idx, num in enumerate(nums):
            key = target - num
            if key in targets:
                return [targets[key], idx]
            else:
                targets[num] = idx
            print(targets)
        return None