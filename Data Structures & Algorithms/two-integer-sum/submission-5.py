class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        twoSum_dict = {} # this dict stores numbers and indices
        for i, num in enumerate(nums): # iterate thru list, i = index, num is value
            difference = target - num # calculate difference needed to reach the target
            if difference in twoSum_dict: # if the difference exists in the dictionary
                return [twoSum_dict[difference], i] # found the numbers, return indices
            twoSum_dict[num] = i # store curr number's index in dict
        # iterating thru nums
        # calc differences
        # check if difference alr stored in the dict, which means we encountered a number that gives us target
        # if it is, we can just return the index of the previously stored number and the current index
        # if not, we store the current number as a key and index i as a value in the dict

            
        