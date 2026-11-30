class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq_set = {}
        max_window_freq = 0
        longest_substr = 0
        left, right = 0, 0
        while(right < len(s)):
            freq_set[s[right]] = freq_set.get(s[right], 0) + 1
            max_window_freq = max(max_window_freq, freq_set[s[right]])
            window_size = right - left + 1
            chars_to_replace = window_size - max_window_freq
            if chars_to_replace <= k:
                longest_substr = max(longest_substr, window_size)
            else:
                freq_set[s[left]] -= 1
                left += 1
            right += 1
        return longest_substr