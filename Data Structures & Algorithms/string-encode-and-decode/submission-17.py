class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for string in strs:
            encoded += str(len(string)) + '#' + string
        return encoded
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            str_len = ''
            while s[i].isdigit() == True:
                str_len += s[i]
                i += 1
            int_len = int(str_len)
            i += 1 # move past delimeter
            curr_string = s[i:int_len+i]
            decoded.append(curr_string)
            i = int_len + i
        return decoded
