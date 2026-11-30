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
            curr_len = int(s[i:j])
            j += 1 # move past delimeter
            decoded.append(s[j:j+curr_len])
            i = j + curr_len
        return decoded
                
