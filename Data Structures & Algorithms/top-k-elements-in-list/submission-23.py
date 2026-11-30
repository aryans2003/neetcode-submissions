class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        
        print(hashmap)
        
        buckets = [ [] for _ in range(len(nums) + 1)]

        for key, value in hashmap.items():
            buckets[value].append(key)

        print(buckets)

        output = []
        
        for i in range(len(buckets) - 1, -1, -1):
            for num in buckets[i]:
                print(num)
                output.append(num)
            if (len(output) == k):
                return output