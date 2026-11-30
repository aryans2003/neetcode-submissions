class Solution:
    def isPalindrome(self, s: str) -> bool:
        forwards = 0
        backwards = len(s) - 1
        while(forwards <= backwards):
            if(s[forwards].isalnum() == False):
                forwards += 1
                continue
            if(s[backwards].isalnum() == False):
                backwards -= 1
                continue
            print("Forward", s[forwards])
            print("Backward", s[backwards])
            if (s[forwards].lower() != s[backwards].lower()):
                return False
            forwards += 1
            backwards -= 1
        return True