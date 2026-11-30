class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {} # dict for frequency, key: frequency, value: value
        for num in nums: # loop thru the number
            # check if the # is alr in the dict
            if num in freq:
                # if it is, then increment the count
                freq[num] += 1
            # if it isnt, then set its count to 1
            else:
                freq[num] = 1
        # once we finished looping, we want to return the k top elements
        # sort the dict by values
        # Sort the dictionary by value (frequency)
        sorted_freq = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        # print(sorted_freq)
        output = []
        for i in range(k):  # Loop k times to get the top k frequent elements
            output.append(sorted_freq[i][0])  # append the key (number) to output
            
        return output
