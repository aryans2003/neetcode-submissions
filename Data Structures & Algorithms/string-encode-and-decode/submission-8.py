class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for string in strs:
            encoded += str(len(string)) + '#' + string
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded = []
        str_length = ''
        int_length = -1
        i = 0
        while(i < len(s)):
            str_length = '' # clear string length
            curr_string = '' # clear curr char
            while(s[i] != '#'):
                str_length += s[i]
                i += 1
            # s[i] is at # here
            i += 1 # moved it after delimeter
            int_length = int(str_length) # got int of string length
            for j in range(i, i + int_length):
                curr_string += s[j]
            decoded.append(curr_string)
            i = i + int_length
        return decoded
            
