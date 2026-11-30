class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def countFreq(string: str) -> List[int]:
            count = [0] * 26
            for char in string:
                count[ord(char) - ord('a')] += 1
            return count
        anagrams_dict = {}
        for string in strs:
            key = tuple(countFreq(string))
            if key in anagrams_dict:
                anagrams_dict[key].append(string)
            else:
                anagrams_dict[key] = [string]
        return list(anagrams_dict.values())