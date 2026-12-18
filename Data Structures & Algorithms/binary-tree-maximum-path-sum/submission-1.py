# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        cachemax = -float('inf')
        # return max(curmax, lmax, rmax)
        # can't do branching paths.  must be linear. each node has max degree of 2 in the path selected
        def helper(root: TreeNode):
            if not root:
                return 0

            lmax = max(0, helper(root.left))
            rmax = max(0, helper(root.right))
            rootmax = root.val + lmax + rmax
            localmax = root.val + max(lmax, rmax)
            nonlocal cachemax
            cachemax = max(cachemax, rootmax)
            return localmax
        
        helper(root)
        return cachemax
        
        
        