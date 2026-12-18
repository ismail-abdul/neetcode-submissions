class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        table = {}
        for num in nums:
            if table.get(num, False):
                return True
            else:
                table[num] = 1
        return False
        


        