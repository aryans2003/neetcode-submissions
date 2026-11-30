class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagram_s = {} # add dict for s
        anagram_t = {} # add dict for t
        for char in s: # insert into dict for s
            if char in anagram_s:
                anagram_s[char] += 1
            else:
                anagram_s[char] = 1
        for char in t: # insert into dict for t
            if char in anagram_t:
                anagram_t[char] += 1
            else:
                anagram_t[char] = 1
        return anagram_s == anagram_t # return equality
            