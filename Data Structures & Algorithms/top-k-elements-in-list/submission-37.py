class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [ [] for _ in range(len(nums) + 1)]
        output = []
        freq = {}
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        
        for key, value in freq.items():
            buckets[value].append(key)


        result = [] 
        
        for i in range(len(buckets) - 1, -1, -1):
            for num in buckets[i]:
                if len(result) == k:
                    return result
                else:
                    result.append(num)
        return result