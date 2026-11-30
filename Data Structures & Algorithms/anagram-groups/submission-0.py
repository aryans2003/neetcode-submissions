class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramsDict = {} # dict to store anagrams, key = anagram signature aka sorted, value = list of words that match
        list_of_lists = []
        for string in strs:
            # convert string into our key format (sorted tuple of chars)
            key = tuple(sorted(string))
            if key in anagramsDict: # check if key in our dict
                anagramsDict[key].append(string) # if so, append string to our list
            else: # if not...
            # create a new list with that string
                anagramsDict[key] = [string]
                
        return list(anagramsDict.values()) # bring it all together, return all its values in list format

        # create a dict of anagrams
        # create a list to output
        # loop thru each string
        # store current string into dict with key being 
