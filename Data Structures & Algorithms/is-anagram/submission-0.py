class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        t1, t2 = {}, {}
        for char in s:
            if char in t1:
                t1[char] += 1
            else:
                t1[char] = 1

        for char in t:
            if char not in t1:
                return False
            elif char in t2:
                t2[char] += 1
            else:
                t2[char] = 1
        
        return t1 == t2
            