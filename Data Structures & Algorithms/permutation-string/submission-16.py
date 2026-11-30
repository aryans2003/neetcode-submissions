class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count_s1 = [0] * 26
        for char in s1:
            count_s1[ord(char) - ord('a')] += 1
        window_size = len(s1)
        for i in range(len(s2)):
            curr_substr = s2[i:i+window_size]
            curr_substr_count = [0] * 26
            for char in curr_substr:
                curr_substr_count[ord(char) - ord('a')] += 1
            if curr_substr_count == count_s1:
                return True
        return False
        
            
            
