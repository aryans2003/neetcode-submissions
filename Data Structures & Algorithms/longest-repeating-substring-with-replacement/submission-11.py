class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, right = 0, 0
        max_chars_in_window = 0
        longest_len = 0
        freq = {}
        while right < len(s):
            freq[s[right]] = freq.get(s[right], 0) + 1
            max_chars_in_window = max(max_chars_in_window, freq[s[right]])
            window_size = right - left + 1
            chars_to_replace = window_size - max_chars_in_window
            if chars_to_replace <= k:
                longest_len = max(longest_len, window_size)
            else:
                freq[s[left]] -= 1
                left += 1
            right += 1
        return longest_len