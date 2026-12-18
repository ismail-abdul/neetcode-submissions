class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        # list reconstruction
        results: list[list] = []
        
            
        def func(solution: list[int], choices: list[int], choice_length: int):
            if choice_length == 0:
                results.append(solution)
                return

            for i in range(len(choices)):
                choice = choices[i]
                choices[i] = None
                if choice is None:
                    continue
                choice_length -= 1
                new_sol = solution + [choice]
                func(new_sol, choices, choice_length)
                choices[i] = choice
                choice_length += 1
        
        func(solution=[], choices=nums, choice_length=len(nums))
        return results
            
        