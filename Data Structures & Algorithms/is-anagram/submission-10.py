class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = [0] * 26
        for idx, char in enumerate(s):
            count[ord(char) - ord('a')] += 1
            count[ord(t[idx]) - ord('a')] -= 1
        print(count)
        for val in count:
            if val != 0:
                return False
        return True