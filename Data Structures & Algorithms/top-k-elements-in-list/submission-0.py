class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # How to get the most frequent elements?
        # Why don't we just sort, then count the element runs?
            # Then keep track of the top 2 longest runs. 
            # could use a heap?  
        
        counts: dict[int, int] = {}
        for num in nums:
            if num in counts: counts[num] += 1
            else: counts[num] = 1
        
        results = [(k, counts[k]) for k in counts]
        results.sort(key = lambda x: x[1])
        return [x[0] for x in results[-k:]]

