class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1 for _ in nums]
        suff = [1 for _ in nums]

        # compute prefixes
        for i in range(1, len(nums)):
            pre[i] = pre[i-1] * nums[i-1]
        print(pre)

        # compute suffixes
        for i in range(len(nums) - 2, -1, -1):
            suff[i] = suff[i+1] * nums[i+1]
        print(suff)

        return [pre[i] * suff[i] for i in range(len(nums))]


