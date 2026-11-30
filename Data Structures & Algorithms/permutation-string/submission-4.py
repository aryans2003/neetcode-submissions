class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # Givens:
        # str s1
        # str s2

        # Return:
        # true -- s2 contains a permutation of s1
        # if a permutation of s1 exists as a substring of s2
        # false -- s2 does not contain a permutation of s1

        # pseudocode for sliding window
        # initialize left = 0
        # for right from 0 to n - 1:
            # add arr[right] to window
            # while window is invalid:
                # remove arr[left] from window
                # increment left
            # update answer if needed
        
        left = 0 # init left pointer
        freq_count = {} # init dict to count chars from s2 window
        freq_s1 = {} # init dict to count chars from s1

        # build freq_s1
        for char in s1: 
            if char in freq_s1:
                freq_s1[char] += 1
            else:
                freq_s1[char] = 1

        # loop thru s2 using index and character
        for right, char in enumerate(s2):
            # add to freq_count
            if char in freq_count:
                freq_count[char] += 1
            else:
                freq_count[char] = 1
            # if the size of the window extended beyond size of s1
            if right - left + 1 > len(s1):
                freq_count[s2[left]] -= 1 # remove count of left char
                if freq_count[s2[left]] == 0: # if count is 0
                    del freq_count[s2[left]] # just delete it from our freq count
                left += 1 # increment left window slide
            # if the size of the window reached size of s1
            if right - left + 1 == len(s1):
                # if that window is equal to s1
                if freq_count == freq_s1:
                    return True # return true, or else keep checking
        return False
                