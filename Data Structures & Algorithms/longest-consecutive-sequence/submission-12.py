class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lcs = 0
        for num in nums:
            if (num + 1) in nums:
                continue
            else:
                print("Starting sequence now with", num)
                curr_seq_num = 0
                while num in nums:
                    print("Num inside loop", num)
                    curr_seq_num += 1
                    print("Curr seq num updae", curr_seq_num)
                    num -= 1
                lcs = max(lcs, curr_seq_num)
        return lcs