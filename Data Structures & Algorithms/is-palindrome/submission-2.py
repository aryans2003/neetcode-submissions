class Solution:
    def isPalindrome(self, s: str) -> bool:
        reversedstr = ''
        for c in s:
            if c.isalnum():
                reversedstr += c.lower()
        return reversedstr == reversedstr[::-1]