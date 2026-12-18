class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for elem in strs:
            res += f'{len(elem)}#{elem}'
        return res

    def decode(self, s: str) -> List[str]:
        result = []
        ptr = 0

        while ptr < len(s):
            print(f'result: {result}')
            ptr2 = ptr
            while s[ptr2] != "#":
                ptr2 += 1
            word_len = int(s[ptr:ptr2])
            # from (# + 1) to end of word
            word = s[ptr2 + 1 : ptr2 + word_len + 1]
            result.append(word)
            ptr = ptr2 + word_len + 1
        
        return result

        
