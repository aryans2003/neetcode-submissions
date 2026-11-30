class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_copy = ''
        s_copy_reversed = ''
        for char in s:
            if char.isalnum():
                s_copy += str(char).lower()
        s_copy_reversed = s_copy[::-1]
        print(s_copy)
        print(s_copy_reversed)
        return s_copy == s_copy_reversed