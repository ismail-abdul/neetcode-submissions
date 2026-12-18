class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        results: list[str] = []
        cur: list[str] = []

        # ockham's razor: 
        def permutations(open_ct: int):
            if open_ct == 0 and len(cur) == 2*n:
                return results.append("".join(cur))
            if open_ct < 0 or len(cur) > 2*n:
                return
            
            cur.append('(')
            permutations(open_ct+1)
            cur[-1] = ')'
            permutations(open_ct-1)
            cur.pop()

        permutations(0)
        return results


"""
   # start with a stack of sorts to capture if u can even add a close parenthese at this given time
        # also keep track of the number of well-formed
        # then pass this info into every subsequent recursive call
        # a final closing will happen where no more can be added. 
        # then you can finally add to the ting bro
        # need to avoid malformed too => 
"""