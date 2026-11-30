class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) < len(nums)
        # set(nums) converts nums to a set
        # len(set(nums)) checks unique elems in nums
        # if unique elems equals true length
        # return if they diff
