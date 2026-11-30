class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest_substr = 0
        left, right = 0, 0
        char_set = set()
        while right < len(s):
            print(char_set)
            print(s[left:right+1])
            print("Right", s[right])
            while char_set and s[right] in char_set:
                print("Remove")
                char_set.remove(s[left])
                left += 1
                print("updated char_set", char_set)
            char_set.add(s[right])
            longest_substr = max(longest_substr, right - left + 1)
            right += 1
        return longest_substr