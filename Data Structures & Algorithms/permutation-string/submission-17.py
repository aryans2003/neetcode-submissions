class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count_s1 = [0] * 26
        for char in s1:
            count_s1[ord(char) - ord('a')] += 1
        window_size = len(s1)
        curr_substr_count = [0] * 26
        for i in range(len(s2)):
            # add s2[i] to the window
            curr_substr_count[ord(s2[i]) - ord('a')] += 1
            # if window too big
            if i >= window_size:
                # remove a char
                curr_substr_count[ord(s2[i - window_size]) - ord('a')] -= 1
            if curr_substr_count == count_s1:
                return True
        return False
        
            
            
