class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest_len = 0
        set_nums = set(nums)
        for num in nums:
            if num - 1 in set_nums:
                continue
            start = num
            curr_len = 0
            while start in set_nums:
                start += 1
                curr_len += 1
            longest_len = max(longest_len, curr_len)
        return longest_len