class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if s1 is None:
            return False
        if len(s1) > len(s2):
            return False
        s1_map = {}
        for char in s1:
            if char in s1_map:
                s1_map[char] += 1
            else:
                s1_map[char] = 1
        s2_map = {}
        for i in range(len(s1)):
            if s2[i] in s2_map:
                s2_map[s2[i]] += 1
            else:
                s2_map[s2[i]] = 1
        if s1_map == s2_map:
            return True
        left, right = 0, len(s1) 
        while(right < len(s2)):
            # Remove the leftmost char
            s2_map[s2[left]] -= 1
            if s2_map[s2[left]] == 0:
                del s2_map[s2[left]]
            left += 1

             # Add the rightmost char
            s2_map[s2[right]] = s2_map.get(s2[right], 0) + 1
            right += 1
            # Check for match
            if s1_map == s2_map:
                return True
        return False