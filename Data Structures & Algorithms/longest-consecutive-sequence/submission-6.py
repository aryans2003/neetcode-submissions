class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest_len = 0
        set_nums = set(nums)
        for num in nums:
            if num - 1 in set_nums:
                continue
            start = num
            curr_len = 0
            while(start in set_nums):
                curr_len += 1
                start += 1
            longest_len = max(curr_len, longest_len)
        return longest_len