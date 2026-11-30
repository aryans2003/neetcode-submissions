class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_dict = {} # set dict
        for i, num in enumerate(nums): # loop thru list
            if num in nums_dict: # if alr in dict
                nums_dict[num] += 1 # increment count
            else: # if not in dict
                nums_dict[num] = 1 # set value to 1
            if nums_dict[num] > 1: # check if value > 1, duplicate
                return True; # return found
        return False; # at end of loop, not found

