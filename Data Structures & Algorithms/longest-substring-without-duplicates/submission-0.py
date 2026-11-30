class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0 # get left, right boundaries of window
        # r should start from the left and grow to the right, that way window is[l,r] and moves from left to right over string
        char_set = set() # hash set to check if char is present in window or not
        longestsubstr = 0 # curr value of longest substr
        while r < len(s):
            # when we encounter a char at index r that is alr present
            while s[r] in char_set:
                # remove chars from hash set that are excluded from the window as the l pointer moves
                # so we remove s[l], the left end of the window sincee that is what exits the window
                char_set.remove(s[l])
                # shrink window by incrementing l pointer until window no longer contains duplicates
                l += 1
            char_set.add(s[r]) # add current char to set
            # at each iteration, update resuult with length of current window
            # if length > current result
            longestsubstr = max(longestsubstr, r - l + 1)
            r += 1 # move the r pointer
        return longestsubstr

            