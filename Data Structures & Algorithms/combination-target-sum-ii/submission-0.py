class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        results = []

        def dfs(i: int, solution: list[int], total: int):
            if total == target:
                nonlocal results
                results.append(solution.copy())
                return
            if total > target or i == len(candidates):
                return
            
            solution.append(candidates[i])
            dfs(i+1, solution, total + candidates[i])
            solution.pop()

            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1

            dfs(i+1, solution, total)
            #end for
        #end function
        if len(candidates) > 0:
            dfs(i=0, solution=[], total=0)
        return results
                

                