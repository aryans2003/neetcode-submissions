class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagram_dict = {}
        anagram_dict2 = {}
        for char in s:
            if char in anagram_dict:
                anagram_dict[char] += 1
            else:
                anagram_dict[char] = 1
        for char in t:
            if char not in anagram_dict:
                return False
            if char in anagram_dict2:
                anagram_dict2[char] += 1
            else:
                anagram_dict2[char] = 1
        if anagram_dict != anagram_dict2:
            return False
        return True