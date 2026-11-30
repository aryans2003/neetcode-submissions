class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = [0] * 26
        for i, char in enumerate(s):
            count[(ord(char) - ord('a'))] += 1
            count[(ord(t[i]) - ord('a'))] -= 1
        for num in count:
            if num != 0:
                return False
        return True