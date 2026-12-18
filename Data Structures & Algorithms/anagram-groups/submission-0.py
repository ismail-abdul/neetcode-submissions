class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # how does one group anagrams together?
        # what is an anagram?
            # given an initial string, the proceeding string is the same IFF
                # the proceeding string contains the same collection of symbols in some (different) configuration

        # can process each word as a dictionary
        # then hash dictionaries // compare them for equality 

        hashes: dict[dict, list[int]] = {}
        for i in range(len(strs)):
            word = strs[i]
            h = [0 for x in range(27)]

            # hash words into dict
            for char in word:
                index = ord(char) % 27
                h[index] += 1
            h = tuple(h)

            if h in hashes: hashes[h].append(i)
            else: hashes[h] = [i]
        
    
        results = [[strs[i] for i in hashes[h]] for h in hashes]
        return results
            
                
