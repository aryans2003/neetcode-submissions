class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for string in strs:
            encoded += str(len(string)) + '#' + string
        print(encoded) 
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            str_len = ''
            while s[i] != '#':
                str_len += s[i]
                i += 1
            int_len = int(str_len)
            i += 1 # move past delimeter
            j = int_len + i
            curr_string = s[i:j]
            decoded.append(curr_string)
            i = j
        return decoded
