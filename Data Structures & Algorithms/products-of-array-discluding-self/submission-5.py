class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums) # get length of list
        
        # Step 1: Build prefix products
        prefix = [1] * length # build prefix list of size length, set to all 1s (for * we dont want 0s)
        for i in range(1, length): # loop from index 1 to the end, skip index 0
            prefix[i] = prefix[i - 1] * nums[i - 1] # each prefix holds product of all elements before index i
            # so multiply stored indices prior to i in both prefix and nums lists
        
        # Step 2: Build suffix products
        suffix = [1] * length # build suffix list of size length, set to all 1s
        for i in range(length - 2, -1, -1): # start from second to last index (length - 2), to index 0 (inclusive w/ until -1), decrement index (-1)
            suffix[i] = suffix[i + 1] * nums[i + 1] # each suffix holds product of all elements after index i
            # so multiply stored indices following i in both prefix and nums list
        
        # Step 3: Multiply prefix and suffix for result
        result = [prefix[i] * suffix[i] for i in range(length)] # multiply prefix and suffix products to get result, append to results array to build final results
        return result