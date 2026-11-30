class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest_len = 0
        left, right = 0, 0
        max_freq_window = 0
        char_freq = {}
        while(right < len(s)):
            if s[right] not in char_freq:
                char_freq[s[right]] = 1
            else:
                char_freq[s[right]] += 1
            max_freq_window = max(max_freq_window, char_freq[s[right]])
            window_size = right - left + 1
            chars_to_replace = window_size - max_freq_window
            if chars_to_replace <= k:
                longest_len = max(longest_len, window_size)
            else:
                char_freq[s[left]] -= 1
                left += 1
            right += 1
        return longest_len
