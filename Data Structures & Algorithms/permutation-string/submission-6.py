class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # edge cases
        if s1 == '':
            return False
        if len(s1) > len(s2):
            return False

        # build s1
        s1_map = {}
        for char in s1:
            if char in s1_map:
                s1_map[char] += 1
            else:
                s1_map[char] = 1
        
        # build s2 of length s1
        s2_map = {}
        for i in range(len(s1)):
            if s2[i] in s2_map:
                s2_map[s2[i]] += 1
            else:
                s2_map[s2[i]] = 1
        
        # check equality
        if s1_map == s2_map:
            return True

        # if not, implement sliding window
        left, right = 0, len(s1)
        while right < len(s2):
            print("Before deleting", s2_map)
            # delete left from window
            s2_map[s2[left]] -= 1
            if s2_map[s2[left]] == 0:
                del s2_map[s2[left]]
            # and increment left
            left += 1

            print("After deleting", s2_map)

            # append right to window
            if s2[right] in s2_map:
                s2_map[s2[right]] += 1
            else:
                s2_map[s2[right]] = 1
            # increment right
            right += 1

            print("After adding right deleting", s2_map)

            # check equality
            if s1_map == s2_map:
                return True
        return False