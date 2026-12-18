class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # for each element in this list, just do 2sum for a target of your choice
        # then o(n) for each element, then O(n^2) for entire list
        nums.sort()
        results = set() # contains actual numbers
        triplets = [] # contains indices 

        for i in range(len(nums)):
            target = 0 - nums[i]
            # print(f"target: {target}")
            
            # do 2 sum from here onwards
            start = 0
            end = len(nums) - 1

            while start < end:
                # print(f'start: {start}, end: {end}')
                if start == i:
                    start += 1
                    start = min([start, len(nums) -1])
                elif end == i:
                    end -= 1
                    end = max([end, 0])

                # print(f'start: {start}, end: {end}')
                
                current = nums[start] + nums[end]
                if current == target and start < end:
                    print([i, start, end])
                    arr = sorted([nums[i], nums[start], nums[end]])
                    results.add(tuple(arr))
                    start += 1
                    end -= 1
                    # since you are looking for unique triplets, we need not consider consecutive indices where the array values are the same
                elif current < target:
                    start += 1
                else:
                    end -= 1
        
        return list(results)