class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # find the start of the list?
        start, end = 0, len(nums)-1

        # exclude increasing portion. end will be the start of the unrotated list
        while nums[start] > nums[end]:
            mid = start + (end - start) // 2
            print(f'start: {start}, end: {end}\nmid: {mid}\n')
            if nums[start] < nums[mid]:
                start = mid
            elif nums[mid] < nums[start]:
                end = mid
            else:
                start = end

        # bin search first half and last half
        a, b = 0, (end - 1) % len(nums)
        print([a,b])
        while a <= b:
            mid = a + (b-a)//2
            print(f'nums[mid]={nums[mid]}')
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                a = mid+1
            else:
                b = mid-1
        
        a, b = end, len(nums) -1
        print([a,b])
        while a <= b:
            mid = a + (b-a)//2
            print(f'nums[mid]={nums[mid]}')
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                a = mid+1
            else:
                b = mid-1
        return -1
