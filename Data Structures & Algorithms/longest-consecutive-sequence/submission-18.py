class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lcs = 0
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        for i, num in enumerate(nums):
            if (num + 1) in freq:
                continue
            curr_lcs = 0
            while num in freq:
                curr_lcs += 1
                num -= 1
            lcs = max(lcs, curr_lcs)
        return lcs
            