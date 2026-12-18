# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good = 0

        def func(root: TreeNode, curmax: int):
            if root is None:
                return None

            if curmax == None:
                curmax = root.val
            
            if root.val >= curmax:
                nonlocal good
                good += 1
            newcurmax = max(curmax, root.val)
            
            # check the left and check the right
            func(root.left, newcurmax)
            func(root.right, newcurmax)
        
        func(root, None)
        return good