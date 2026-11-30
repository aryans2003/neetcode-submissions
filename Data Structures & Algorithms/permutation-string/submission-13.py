class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if not s1 or len(s1) > len(s2):
            return False
        s1_freq = {}
        for char in s1:
            s1_freq[char] = s1_freq.get(char, 0) + 1
        s2_freq = {}
        for i in range(len(s1)):
            s2_freq[s2[i]] = s2_freq.get(s2[i], 0) + 1
        if s1_freq == s2_freq:
            return True
        left, right = 0, len(s1)
        while right < len(s2):
            s2_freq[s2[left]] -= 1
            if s2_freq[s2[left]] == 0:
                del s2_freq[s2[left]]
            left += 1
            s2_freq[s2[right]] = s2_freq.get(s2[right], 0) + 1
            if s1_freq == s2_freq:
                return True
            right += 1
        return False