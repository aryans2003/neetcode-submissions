class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1
        
        buckets = [ [] for _ in range(len(nums) + 1)]

        for key, value in hashmap.items():
            buckets[value].append(key)

        print(buckets)
        
        output = []

        for i in range(len(nums), -1, -1):
            print(buckets[i])
            for num in buckets[i]:
                output.append(num)
                if len(output) == k:
                    return output
        return []