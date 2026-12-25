from collections import defaultdict
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        pali_cache: List[List[int]] = [[0] * len(s) for _ in range(len(s))]

        def isPali(s: str, i: int, j: int) -> bool:
            # if (i < 0 or i >= len(s) or j < 0 or j >= len(s) or j > i):
            nonlocal pali_cache
            # print(f'prefix: {s[i:j+1]}')
            start_conds = [i > j, i < 0, i >= len(s), j < 0, j >= len(s)]
            if (any(start_conds)):
                # print("failed start conds")
                return False
            if pali_cache[i][j] == 1:
                # print("cached and True")
                return True
            elif pali_cache[i][j] == -1:
                # print("cached and False")
                return False
            
            a,b = i,j
            while a <= b:
                if s[a] != s[b]:
                    pali_cache[i][j] = -1
                    return False
                a,b = a+1,b-1
            pali_cache[i][j] = 1
            return True

        def genPaliArr(inp: str, start: int) -> List[List[str]]:
            # print(f'inp: {inp}, start: {start}')
            ret_arr: List[List[str]] = []
            if start == len(inp):
                # print('fin')
                return ret_arr
            
            for j in range(start, len(inp)):
                prefix = s[start: j+1]
                # print(f'prefix: {prefix}')
                if isPali(s, start, j):
                    pali_suffix_opts = genPaliArr(s, j+1)
                    if pali_suffix_opts == []:
                        ret_arr.append([prefix])
                    else:
                        pali_arrs = [[prefix] + opt for opt in pali_suffix_opts]
                        print(pali_arrs)
                        ret_arr += pali_arrs
                # else:
                #     continue
            # end for
            # print('fin\n')
            return ret_arr
        
        ret = genPaliArr(s, 0)
        return ret
"""
mb it's easier to compute from an unsplit state

aabbaa

a, ... doesn't work in an off itself, so instead, 

mb it's easier to just computer all possible partitions but eliminate bad branches early, 


consider a string of length n (123...n)
~~initially there are n-1 splits to do -> n-1 partitions~~
split the string s.t. the LHS is immutable-> n-1 partitions
on each partitions, there are n-2 further partitions on that
(need to avoid repeat partitions as well)


How to split s intro substrings where s is a palindrome
        all substrings of length 1 -> the unique set of chars used in s
        length 2 -> repetitions of letter
        length n+1 -> xyx s.t. y /in set([char for char in s]), x is a sequence of letters s.t. each char is a char in s AND the number of repetitions of a char doesn't exceed the number of reps of the char in s


        find all selections of strings that can be palindromic
        i.e. aabaa -> aa itself can be palindromic, all letters can be palindromes, 

        how to make a palindrome -> L C R -> ?[L,C,R, LC, CR, LCR]
        and one has to repeat this over a crap ton of things

        is there an inefficient means of getting all these combinations
        what actually is a substring? -> does the original order have to be preserved or nah ? -> NO. you can pick any combo of letters to form you're palindrome


        let a - e be the unique letters provided
        a b c d e 
        i guess you can build on top of the palindromes you already have
            can we palindrom-ify the letter "a"
                meth 1: surround with matching palindrome instances 
                meth 2: is there another instance of this one
                if so, use that solution
            can we also do so for the other letters at the centre
            then consider those new combinations and try to run it again
            if no new palindromic combos can be made, stop

        keep a copy of the new solutions made -> use these to continue finding palindromic combinations
"""
