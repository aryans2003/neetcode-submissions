class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ''
        for s in strs:
            output += str(len(s)) + '#' + s
        return output
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            # Read length
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            j += 1  # skip past '#'
            res.append(s[j:j+length])
            i = j + length
        return res