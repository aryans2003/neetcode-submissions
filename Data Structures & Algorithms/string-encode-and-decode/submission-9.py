class Solution:

    def encode(self, strs: List[str]) -> str:
        # encoded = ''
        # for string in strs:
            # encoded += str(len(string)) + '#' + string
        # return encoded
        return ''.join(str(len(s)) + '#' + s for s in strs)
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            # read string length until we hit '#'
            j = i
            while s[j] != '#':
                j += 1
            str_length = s[i:j]            # length in string form
            int_length = int(str_length)   # convert to int
            j += 1                         # move past '#'
            
            # slice out the string directly
            curr_string = s[j:j+int_length]
            decoded.append(curr_string)
            
            # move pointer forward
            i = j + int_length
        return decoded
