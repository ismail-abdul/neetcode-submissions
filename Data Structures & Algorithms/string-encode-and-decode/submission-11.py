class Solution:

    def encode(self, strs: List[str]) -> str:
        # count the number of chars then a delimeter
        # repeat for every word
        # issues comes with parsing numbers correctly afterwards
        res = ""
        for word in strs:
            prefix = f'{len(word)}#'
            res += prefix
            res += word
        return res

    def decode(self, s: str) -> List[str]:
        # read length up to delimeter
        res = []
        start, end = 0,0

        while start < len(s):
            # print(f'res: {res}')
            # read up to delimiter
            while s[end] != '#':
                end += 1
            
            print(s[start:end])
            length = int(s[start: end])
            start = end + 1
            end = start + length # lands on index of first digit of next word's length as a string
            word = s[start: end]
            res.append(word)

            start = end 
        return res



