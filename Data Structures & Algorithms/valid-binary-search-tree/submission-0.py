# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def _isValidBST(root: Optional[TreeNode], _curmax: Optional[int], _curmin: Optional[int]) -> bool:
            # you need to inuit & then rationalise how to compute/track the upper and lower bound of permitted values during the DFS

            if root is None: return True
            curmax = _curmax if _curmax is not None else float('inf')
            curmin = _curmin if _curmin is not None else -float('inf')

            if root.val >= curmax or root.val <= curmin:
                return False

            left = root.left
            right = root.right
            
            # check against lower and upper bound
            if left:
                # global check
                if left.val >= curmax or left.val <= curmin:
                    return False
                # use roo.tval to form new max if necessary
                newmax = root.val
                newmin = curmin
                res = _isValidBST(left, newmax, newmin)
                if not res:
                    return False

            if right:
                # global check
                if right.val >= curmax or right.val <= curmin:
                    return False
                newmin = root.val
                newmax = curmax
                res = _isValidBST(right, newmax, newmin)
                if not res:
                    return False
            
            return True
        # end function
        return _isValidBST(root, None, None)


            
