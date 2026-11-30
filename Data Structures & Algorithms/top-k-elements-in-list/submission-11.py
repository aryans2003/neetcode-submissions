class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in hashmap.items():
            buckets[freq].append(num)

        output = []

        print("Buckets", buckets)
        
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                output.append(num)
            if(len(output) == k):
                return output


