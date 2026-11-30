class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_count = {} # create dict to hold character count
        left = 0 # set left window
        longest_substr = 0 # var to track longest substring
        max_count = 0 # var to decrease runtime from O(M*N) to O(N)
        for right, char in enumerate(s): # loop thru each idx and char of string
            # append char in char_count
            if char not in char_count:
                char_count[char] = 1
            else:
                char_count[char] += 1
            # num_replacements = len(window) - freq(most_freq_char)
            max_count = max(max_count, char_count[char])
            num_replacements = (right - left + 1) - max_count
            # if num replacements exceeds k
            if(num_replacements > k):
                # shrink the window
                if s[left] in char_count:
                    char_count[s[left]] -= 1
                if char_count[s[left]] == 0:
                    del char_count[s[left]]
                left += 1
            longest_substr = max(longest_substr, right - left + 1)
        return longest_substr

