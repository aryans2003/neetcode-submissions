class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [ [] for _ in range(len(nums) + 1) ]
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        for key, value in freq.items():
            buckets[value].append(key)
        output = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                output.append(num)
            if len(output) == k:
                return output
        return False
