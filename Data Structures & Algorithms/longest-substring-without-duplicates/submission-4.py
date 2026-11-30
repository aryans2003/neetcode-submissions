class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest_len = 0
        left, right = 0, 0
        char_set = set()
        while(right < len(s)):
            print(s[left:right+1])
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            longest_len = max(longest_len, right - left + 1)
            char_set.add(s[right])
            right += 1
        return longest_len