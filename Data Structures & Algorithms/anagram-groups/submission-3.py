class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        def countFreq(string: str) -> List[int]:
            count = [0] * 26
            for char in string:
                count[ord(char) - ord('a')] += 1
            return count
        
        groups = {}
        for string in strs:
            key = tuple(countFreq(string))
            if key in groups:
                groups[key].append(string)
            else:
                groups[key] = [string]
        return list(groups.values())
            