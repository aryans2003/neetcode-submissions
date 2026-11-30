class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} # key: tuple(count + array), value: list of strings
        for string in strs:
            key = tuple(self.countFreq(string))
            if key in groups:
                groups[key].append(string)
            else:
                groups[key] = [string]
        return list(groups.values())
            
    def countFreq(self, s: str) -> List[int]:
        # helper function to count the frequency of each char in a string
        # output is an array of integers
        count = [0] * 26
        for char in s:
            count[ord(char) - ord('a')] += 1
        return count # return the array of integers of counted frequencies of characters
