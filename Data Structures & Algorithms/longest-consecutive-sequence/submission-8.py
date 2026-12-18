class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        fwd: dict[int, int] = {} # (start, end)
        bwd: dict[int, int] = {} # (end, start)

        if len(nums) == 0:
            return 0

        for num in nums:
            # print(f'\nnum: {num}')
            if num in fwd or num in bwd:
                continue

            if num+1 in fwd and num-1 in bwd:
                # print("its' inbetween")
                end = fwd.pop(num+1)
                start = bwd.pop(num-1)
                fwd[start] = end
                bwd[end] = start
            
            elif num+1 in fwd:
                # print("num+1 in fwd")
                end = fwd.pop(num+1)
                fwd[num] = end
                # update bwd
                bwd[end] -= 1

            elif num-1 in bwd:
                # print("num-1 in bwd")
                start = bwd.pop(num-1)
                bwd[num] = start
                # update fwd
                fwd[start] += 1

            else:
                # print("floating")
                fwd[num] = num
                bwd[num] = num

            # print(fwd)
            # print(bwd)
        start =  max(fwd, key= lambda x: fwd[x] - x)
        return fwd[start]-start+1
    

      # Keep track of current possible sequences
        # When reading each element, try to find an exisiting element s.t:
            # the exisitng element is one above OR one below 
        # that permits the formation of a sequence
        # but we may need to combine sequences as we form them
        # so when we add something new to a sequence, we need to check if we can concatenate our sequences
        # and that process must be repeated recursively. 

        # that way, we prevent forming overlapping sequences

                        # # add to beginning
                # end = fwd[num+1]
                # fwd.pop(num+1)
                # fwd[num] = end
                # # update bwd
                # bwd[end] -= 1

                # # add to end
                # start = bwd[num-1]
                # bwd.pop(num-1)
                # bwd[num] = start
                # # update fwd
                # fwd[start] += 1