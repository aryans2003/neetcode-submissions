class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # build freq dict
        freq_dict = {}
        for num in nums:
            if num in freq_dict:
                freq_dict[num] += 1
            else:
                freq_dict[num] = 1
        
        # perform bucket sort
        # initialize buckets to empty LISTS of len(nums) + 1
        buckets = []
        for _ in range(len(nums) + 1):
            buckets.append([])
        
        # loop thru key, value pair in freq_dict
        # key is #
        # value is freq
        for key, value in freq_dict.items():
            buckets[value].append(key)
        output = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                output.append(num)
                if len(output) == k:
                    return output