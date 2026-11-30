class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def countFreq(string: str) -> List[int]:
            count = [0] * 26
            for char in string:
                count[ord(char) - ord('a')] += 1
            return count
            
        hashmap = {}
        for string in strs:
            key = tuple(countFreq(string))
            if key in hashmap:
                hashmap[key].append(string)
            else:
                hashmap[key] = [string]
        
        return list(hashmap.values())