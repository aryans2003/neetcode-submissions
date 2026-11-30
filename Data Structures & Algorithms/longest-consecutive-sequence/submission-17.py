class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lcs = 0
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        for num in nums:
            if (num + 1) in freq:
                continue
            else:
                curr_seq_num = 1
                while (num - 1) in freq:
                    curr_seq_num += 1
                    num -= 1
                lcs = max(lcs, curr_seq_num)
        return lcs