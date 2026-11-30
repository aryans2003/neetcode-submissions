class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest_len = 0
        for num in nums:
            if num - 1 in nums_set:
                continue
            curr_len = 0
            start = num
            while start in nums_set:
                start += 1
                curr_len += 1
            longest_len = max(longest_len, curr_len)
        return longest_len
            