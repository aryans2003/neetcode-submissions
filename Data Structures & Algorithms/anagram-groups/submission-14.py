class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = {}
        output = []
        for i, string in enumerate(strs):
            sorted_string = sorted(strs[i])
            joined_sorted = "".join(sorted_string)
            if joined_sorted in freq:
                index = freq[joined_sorted]
                output[index].append(string)
            else:
                index = len(output)
                freq[joined_sorted] = index
                output.append([string])
        return output
        