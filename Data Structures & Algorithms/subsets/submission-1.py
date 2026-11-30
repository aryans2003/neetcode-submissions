class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        def backtrack(nums, path, output):
            # base case
            if not nums:
                output.append(path)
                return
            
            # Option 1: include nums[0]
            backtrack(nums[1:], path + [nums[0]], output)
            
            # Option 2: exclude nums[0]
            backtrack(nums[1:], path, output)
        
        output = []
        backtrack(nums, [], output)
        return output
