class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        def backtrack(nums, output, path):
            if not nums:
                output.append(path)
                return
            # option 1: include nums[0]
            backtrack(nums[1:], output, path + [nums[0]])
             # option 1: exclude nums[0]
            backtrack(nums[1:], output, path)
        output = []
        path = []
        backtrack(nums, output, path)
        return output