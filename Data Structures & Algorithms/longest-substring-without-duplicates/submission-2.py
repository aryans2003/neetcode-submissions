class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        substring_set = set()
        longest_len = 0
        while(right < len(s)):
            print("Substring set after adding right", substring_set)
            while s[right] in substring_set:
                substring_set.remove(s[left])
                left += 1
            substring_set.add(s[right]) # add right to set
            longest_len = max(longest_len, (right - left + 1))
            right += 1
        return longest_len