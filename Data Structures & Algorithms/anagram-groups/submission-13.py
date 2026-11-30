class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def countFreq(s: str) -> List[int]:
            freq = [0] * 26
            for char in s:
                freq[ord(char) - ord('a')] += 1
            return freq
        
        hashmap = {}
        for string in strs:
            key = tuple(countFreq(string))
            if key in hashmap:
                hashmap[key].append(string)
            else:
                hashmap[key] = [string]
        
        return list(hashmap.values())