class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest_length = 0
        
        for num in nums:
            length = 0 # reset length count
            start = num # let's start trying to build a sequence at num
            while start in nums: # if start is in nums
                length += 1 # increment length of sequence
                start -= 1 # decrement start
            longest_length = max(longest_length, length) # update max if applicable
        return longest_length
                