class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_freq = {}
        max_window_size = 0
        longest_len = 0
        left, right = 0, 0
        while(right < len(s)):
            if s[right] in char_freq:
                char_freq[s[right]] += 1
            else:
                char_freq[s[right]] = 1
            max_window_size = max(max_window_size, char_freq[s[right]])
            window_size = right - left + 1
            chars_to_replace = window_size - max_window_size
            if chars_to_replace <= k:
                longest_len = max(longest_len, window_size)
            else:
                char_freq[s[left]] -= 1
                left += 1
            right += 1
        return longest_len