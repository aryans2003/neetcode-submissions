class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join(str(len(string)) + '#' + string for string in strs)
    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            str_len = s[i:j]
            int_len = int(str_len)
            j += 1 # move past delimeter
            curr_string = s[j:j+int_len]
            decoded.append(curr_string)
            i = j + int_len
        return decoded
