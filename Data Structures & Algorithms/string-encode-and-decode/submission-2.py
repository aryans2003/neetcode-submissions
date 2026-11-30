class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = "" # var for encoded string
        for string in strs:
            encoded += str(len(string)) + "#" + string
            # for each string, append the previously encoded string(s),
            # the length of the string, a delimeter #, and the actual string
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded_list = []
        i = 0
        while i < len(s): # starts at 0 goes to length of string
            # read the length prefix up until '#'
            j = i # starts at 0 
            while s[j] != "#":
                j += 1 # increment index of char in string
            length = int(s[i:j]) # length of string is the length given by positions 0 to j (end of length prefix)
            # it is useful to not only consider a single digit for the length in cases of > 10 length strings
            # so we slice from index 0 to the index j which is the char right before eour delimeter
            j += 1 # now we move over our delimeter
            decoded_list.append(s[j : j + length]) # and append the actual string itself
            # given by sliccinng from j (moved over delimeter) to j + string length
            i = j + length # update index i to move to the next string
        return decoded_list