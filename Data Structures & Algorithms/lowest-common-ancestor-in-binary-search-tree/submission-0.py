# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        # Faster solution: abuse BST search propery to find results in once search. Find results by acknowleding that if two nodes are provably in adjacent subtrees, the subtree parent is the LCA because no other node that is lower could be an LCA

        while True:
            if root == p or root == q:
                return root
            if root.val < p.val and root.val < q.val:
                root = root.right
            elif root.val > p.val and root.val > q.val:
                root = root.left
            else:
                return root