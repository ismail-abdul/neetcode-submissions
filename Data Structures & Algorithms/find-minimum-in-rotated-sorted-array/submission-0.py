class Solution:
    def findMin(self, nums: List[int]) -> int:
        start = 0
        end = len(nums) - 1
        while nums[start] > nums[end]:
            print(f'start: {start} end: {end}')
            mid = (start + end) // 2
            if nums[mid] > nums[start]:
                start = mid 
            elif nums[mid] == nums[start]:
                return nums[end]
            else:
                end = mid
        return nums[start]