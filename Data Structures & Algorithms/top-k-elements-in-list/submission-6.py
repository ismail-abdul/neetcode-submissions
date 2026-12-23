from collections import defaultdict
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = defaultdict(int)
        for num in nums:
            counter[num] += 1

        nodes = [(-counter[key], key) for key in counter]
        heapq.heapify(nodes)
        topk = []
        while len(topk) != k:
            topk.append(heapq.heappop(nodes)[1])

        return topk
            
        
        