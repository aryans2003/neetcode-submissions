class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        top_freq = []
        freq_elems = {}
        for num in nums:
            if num in freq_elems:
                freq_elems[num] += 1
            else:
                freq_elems[num] = 1
        # so we built the dict, key = #, val = frequency
        # created list for top freq elements
        # sort the hashmap in DESCENDING order
        sorted_dict = dict(sorted(freq_elems.items(), key=lambda item: item[1], reverse = True))
        print(sorted_dict)
        for i, key in enumerate(sorted_dict):
            if(i < k):
                top_freq.append(key)
                i += 1
            else:
                break
        return top_freq
