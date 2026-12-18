# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # what is the recursive pattern of each traversal type?

        # how do they complemet each other

        # when you reach a node during an in-order traversal, it means you have all ready visited all the nodes on its left already

        # so for that first node in the pre-order, consider all the nodes that come before that node's value for the in-order traversal to be on the left. 

        # then the 2nd node in the pre-order should correspond to the start of the "left or right" subtree (think of python shortcut) 

        # recursive structure: take subsectionf of the list and work as needed. kind of work pointers back and forth against each other. a little bit of a two pointer strategy where one pointer progresses at a time

        inordermap = {inorder[i]: i for i in range(len(inorder))}
        
        def _buildTree_(pre_start, pre_end, in_start, in_end):
            if pre_start == pre_end:
                return None

            root = TreeNode(preorder[pre_start])

            # index = inorder.index(root.val, in_start, in_end)
            index = inordermap[root.val]
            left_size = index - in_start

            pl_start = pre_start + 1
            pl_end = pre_start + 1 + left_size
            il_start = in_start
            il_end = index

            pr_start = pl_end
            pr_end = pre_end
            ir_start = index + 1
            ir_end = in_end

            root.left = _buildTree_(
                pl_start,
                pl_end,
                il_start,
                il_end,
            )

            root.right = _buildTree_(
                pr_start,
                pr_end,
                ir_start,
                ir_end,
            )

            return root

        return _buildTree_(
            0,
            len(preorder),
            0,
            len(inorder),
        )