class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # build frequency dictionary
        freq_dict = {}
        for num in nums:
            if num in freq_dict:
                freq_dict[num] += 1
            else:
                freq_dict[num] = 1
        
        # create bucket array of len: len(nums) + 1 -- max possible freq for every #
        buckets = [[] for _ in range(len(nums) + 1)]

        # buckets[freq] contains list of numbers with frequency 'freq'

        # iterate over freq_dict.items(), append numbers to buckets[freq]

        for key, value in freq_dict.items():
            # key = #
            # value = freq
            buckets[value].append(key) # append number to bucket's list
        
        output = []

        # iterate buckets from high frequency to low frequency, collect #s until k reached
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                output.append(num)
                if len(output) == k:
                    return output
        