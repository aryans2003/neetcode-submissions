class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest_len = 0
        nums_set = set(nums)
        for num in nums:
            if num - 1 in nums_set:
                continue
            start = num
            curr_len = 0
            while (start in nums_set):
                start += 1
                curr_len += 1
            longest_len = max(longest_len, curr_len)
        return longest_len