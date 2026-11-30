class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # edge case checks
        if s1 == '' or len(s1) > len(s2):
            return False
        # build s1
        s1_map = {}
        for char in s1:
            s1_map[char] = s1_map.get(char, 0) + 1
        # build s2 up till len of s1
        s2_map = {}
        for i in range(len(s1)):
            s2_map[s2[i]] = s2_map.get(s2[i], 0) + 1
        # equality checkpoint
        if s1_map == s2_map:
            return True
        # if not, implement sliding window
        left, right = 0, len(s1)
        while(right < len(s2)):
            print(s2[left:right+1])
            # remove left from s2_map
            s2_map[s2[left]] -= 1
            if s2_map[s2[left]] == 0:
                del s2_map[s2[left]]
            left += 1

            # add right to s2_map
            s2_map[s2[right]] = s2_map.get(s2[right], 0) + 1

            # equality check
            if s1_map == s2_map:
                return True
            
            # if not, increment right
            right += 1
        return False