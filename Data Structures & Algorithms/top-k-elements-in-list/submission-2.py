class Solution:
    def naive_topKFrequent(self, nums: List[int], k: int) -> List[int]:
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

    def topKFrequent(self, nums: List[int], k:int) -> List[int]:
        # Improvements? -> use heapify in O(n) and pop k times in O(k log n)
        # Could sort into buckets and then count their instances. 
        # Or sort by count instances. 

        # Rehash the elements in our dictionary to reverse the keys and values 
        # Then you can select by reverse-traversing the list

        counts: dict[int, int] = {}
        for num in nums:
            if num in counts: counts[num] += 1
            else: counts[num] = 1
        
        indices = range(len(nums), 0, -1)
        rev_counts = {i:[] for i in indices}
        for key,val in counts.items():
            rev_counts[val].append(key)
        
        # print(rev_counts)

        # how to get the top k? => grab the k elements and output results
        results = []
        i = len(nums)
        while len(results) != k :
            arr = rev_counts.get(i, 0)
            if len(arr) > 0:
                results.append(arr[-1])
                arr.pop()
            else:
                i -= 1
        
        return results
