class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lcs = 0 
        seq = {}
        for num in nums:
            seq[num] = seq.get(num, 0) + 1
        for num in nums:
            if (num + 1) in seq:
                continue
            curr_lcs = 1
            while (num - 1) in seq:
                curr_lcs += 1
                num -= 1
            lcs = max(lcs, curr_lcs)
        return lcs
            