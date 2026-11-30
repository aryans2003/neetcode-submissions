class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # sort input array
        result = [] # create resulting list for output
        for i in range(len(nums)): # loop thru nums
            if i > 0 and nums[i] == nums[i - 1]:
                continue # skip duplicates
            l, r = i + 1, len(nums) - 1
            # set left pointer to index + 1, right pointer to last elem
            # set left to index + 1 b/c we want 3 numbers, so we can use current, next, and last
            while l < r: # scan list
                total = nums[i] + nums[l] + nums[r]
                # calculate total as current #, next #, and last #
                if total < 0: # if our total is < 0 in sorted array
                    l += 1  # we want to move left to get higher numbers (higher total)
                elif total > 0: # if total > 0 in sorted array
                    r -= 1 # we move right to get lower numbers (lower total)
                else: # if total == 0
                    result.append([nums[i], nums[l], nums[r]]) # append condition satisfying result
                    # we want all unique triplets not just one
                    l += 1 # move pointers
                    r -= 1 # move pointers
                    while l < r and nums[l] == nums[l - 1]: # skip duplicates from l
                        l += 1
                    while l < r and nums[r] == nums[r + 1]: # skip duplicates from r
                        r -= 1
        return result
                
