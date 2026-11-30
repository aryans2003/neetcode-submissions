class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest_len = 0

        for num in num_set:
            # start only from the beginning of a sequence
            if num - 1 in num_set:
                continue
            
            curr_num = num
            curr_len = 1
            
            while curr_num + 1 in num_set:
                curr_num += 1
                curr_len += 1
            
            longest_len = max(longest_len, curr_len)
        
        return longest_len
