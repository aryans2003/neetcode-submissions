class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        char_set = set()
        longest_substr = 0
        while right < len(s):
            while char_set and s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            char_set.add(s[right])
            longest_substr = max(longest_substr, right - left + 1)
            right += 1
        return longest_substr