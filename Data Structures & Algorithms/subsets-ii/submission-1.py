class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        """ To prevent the creation of dupllicates, you need to handle duplicate numbers in nums bag carefully.

        Approach: recursively build upon existing solutions you've already found. 
         
        Speciifically, on n+1 instance, you need to sk...

        | [] | [1] | [2], [1,2] | ![2], ![1,2], [2,2], [1,2,2] |

        Only gen new elements from the most recently generated elements.
        """
        nums.sort()
        results = [[]]

        # only build off of newly generated numbers g star

        def func(start: int = 0, prev_length: int = 0):
            if start == len(nums):
                return
            choice = nums[start]

            if start > 0 and choice == nums[start-1]:
                temp = len(results)
                for i in range(prev_length, len(results)):
                    elem = results[i]
                    results.append((elem + [choice]))
                prev_length = temp
            else:
                prev_length = len(results)
                for i in range(prev_length):
                    elem = results[i]
                    results.append(elem + [choice])
                #end for
            func(start+1, prev_length)
        
        func(0, 0)
        return results