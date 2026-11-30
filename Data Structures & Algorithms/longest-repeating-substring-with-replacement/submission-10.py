class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, right = 0, 0
        max_char_in_window = 0
        longest_len = 0
        char_freq = {}
        while right < len(s):
            print(s[left:right+1])
            print(char_freq)
            char_freq[s[right]] = char_freq.get(s[right], 0) + 1
            max_char_in_window = max(max_char_in_window, char_freq[s[right]])
            window_size = right - left + 1
            chars_to_replace = window_size - max_char_in_window
            if chars_to_replace <= k:
                longest_len = max(longest_len, window_size)
            else:
                char_freq[s[left]] -= 1
                if char_freq[s[left]] == 0:
                    del char_freq[s[left]]
                left += 1
            right += 1
        return longest_len