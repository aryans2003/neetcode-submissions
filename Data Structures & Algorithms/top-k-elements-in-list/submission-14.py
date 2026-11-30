class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1) build hashmap
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1

        # 2) build buckets arr
        buckets = [ [] for _ in range(len(nums) + 1)]

        # 3) loop thru hashmap items() and build buckets arr
        for key, value in hashmap.items():
            buckets[value].append(key)

        # 4) create output list
        output = []

        # 5) build output list by iter buckets (reverse order)
        # format: (start, stop, iter)
        for i in range(len(buckets) - 1, 0, -1):
            # for each "idx" of buckets (in reverse)
            # append its 'num'
            for num in buckets[i]:
                output.append(num)
            # if length == k we got the top k elems
            if len(output) == k:
                return output
