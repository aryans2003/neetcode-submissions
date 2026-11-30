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
            # read length
            string_len = ""
            while i < len(s) and s[i] != "#":
                string_len += s[i]
                i += 1
            if string_len == "":
                break

            string_len_int = int(string_len)

            i += 1  # skip '#'
            string_to_append = s[i : i + string_len_int]
            decoded.append(string_to_append)
            i += string_len_int  # move past the actual string

        return decoded