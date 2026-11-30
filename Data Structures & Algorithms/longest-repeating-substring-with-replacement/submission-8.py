class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest_len = 0
        max_window_len = 0
        freq = {}
        left, right = 0, 0
        while(right < len(s)):
            freq[s[right]] = freq.get(s[right], 0) + 1
            max_window_len = max(max_window_len, freq[s[right]])
            window_size = right - left + 1
            chars_to_replace = window_size - max_window_len
            if chars_to_replace <= k:
                longest_len = max(longest_len, window_size)
            else:
                freq[s[left]] -= 1
                left += 1
            right += 1
        return longest_len