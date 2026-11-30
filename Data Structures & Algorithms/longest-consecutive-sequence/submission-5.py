class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest_len = 0
        nums_set = set(nums)
        for num in nums:
            if num - 1 in nums_set:
                continue
            start = num
            curr_len = 0
            while(start in nums_set):
                print("start", start)
                curr_len += 1
                print("curr_len after adding", curr_len)
                start += 1
                print("start after adding", start)
            longest_len = max(longest_len, curr_len)
        return longest_len