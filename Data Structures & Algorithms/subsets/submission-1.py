class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = [[]]
        print(f'results: {results}')

        for num in nums:
            arr = []
            print(f'results : {results}')
            
            for r in results:
                print(f'r: {r}')
                a = deepcopy(r)
                a.append(num)
                arr.append(a)
            
            for elem in arr:
                results.append(elem)
        
        return results

        