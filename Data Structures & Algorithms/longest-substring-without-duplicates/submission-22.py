class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = {}
        left = 0
        right = 0
        longest = 0
        while right < len(s):
            if s[right] in chars:
                left = max(left, chars[s[right]] + 1)
            chars[s[right]] = right
            longest = max(longest, right - left + 1)
            right += 1
        return longest
        