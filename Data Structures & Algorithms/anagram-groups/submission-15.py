class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = ['' for _ in range(len(strs))]
        freq = defaultdict(list)
        for string in strs:
            count = [0] * 26
            for char in string:
                count[ord(char) - ord('a')] += 1
            freq[tuple(count)].append(string)
        return list(freq.values())