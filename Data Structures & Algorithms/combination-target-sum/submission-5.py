from collections import defaultdict

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        results: set[dict[int, int]] = set() 

        # need to not go back on old numbers
        # keep an index for the number in the candidates you are currently on.
        # stops you from repeating solutions

        def _func(i: int, solution: dict[int], goal: int):
            if goal < 0:
                return
            if goal == 0:
                sol_arr = []
                for key in candidates:
                    count = solution.get(key, 0)
                    sol_arr += [key]*count
                nonlocal results
                results.add(tuple(sol_arr))
                return 
            
            for j in range(i, len(candidates)):
                key = candidates[j]
                search = goal - key
                if solution.get(key) is None:
                    solution[key] = 0
                solution[key] += 1
                _func(j, solution, search)
                solution[key] -= 1

        _func(i=0, solution=dict(), goal=target)
        results = [list(elem) for elem in results]
        # filter out non unique results
        return results


                