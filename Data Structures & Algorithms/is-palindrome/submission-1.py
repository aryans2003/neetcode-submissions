class Solution:
    def isPalindrome(self, s: str) -> bool:
        # O(n) runtime, O(1) spacetime
        left = 0 # pointer for left
        right = len(s) - 1 # pointer for right

        while left < right: # outer loop
            # move left pointer forward if not alphanumeric
            while left < right and not s[left].isalnum(): # not alphanumeric
                left += 1 # move forward
            
            # move right pointer backward if not alphanumeric
            while left < right and not s[right].isalnum():
                right -= 1

            # compare chars (ignore case)
            if s[left].lower() != s[right].lower():
                return False
            
            left += 1
            right -= 1

        # if completes. true
        return True