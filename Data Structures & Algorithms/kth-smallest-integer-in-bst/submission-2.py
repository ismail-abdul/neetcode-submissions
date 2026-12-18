# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        counter = 0
        
        def func(root):
            nonlocal counter
            if root is None:
                return
            
            r,l = root.right,root.left
            l_res = func(l)
            if l_res is not None:
                return l_res
            counter += 1
            if counter == k:
                return root.val
            r_res = func(r)
            if r_res is not None:
                return r_res
        
        return func(root) 