class Solution:
    """
    table = {}
        # rep = 0
        largest = 0
        for i in range(len(s)):
            if s[i] in table:
                index = table[s[i]]
                table[s[i]] = i
                if s[i] != s[rep]: largest = max(largest, i-rep+1)
                else: largest = max(largest, i-rep)
                largest = max(largest, i-index)
                rep = i
            else:
                table[s[i]] = i
                largest = max(largest, i-rep+1)
        return largest
    """
    def lengthOfLongestSubstring(self, s: str) -> int:
        # dynamically growing window of looking. 
        # keep track of largest sub w/o repetition. 
        # when duplicate is found, consider the index at which the first instance was found
        # recalc size of potential largest
        # update actual, external, largest 
        # repeat until the string has been passed through

        table = {}
        largest = 0
        left = 0
        for i in range(len(s)):
            if s[i] in table:
                left = max(left, table[s[i]]+1)
            largest = max(i-left+1, largest)
            table[s[i]] = i
        return largest


        