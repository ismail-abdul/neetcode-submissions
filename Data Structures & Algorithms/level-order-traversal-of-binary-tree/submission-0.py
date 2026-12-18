# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        levels: list[list[int]] = []
        nodes: list[TreeNode] = [root]

        while nodes:
            # print([n.val for n in nodes])
            levels.append([x.val for x in nodes])
            limit = len(nodes)

            for node in nodes[:limit]:
                if node.left:
                    nodes.append(node.left)
                if node.right:
                    nodes.append(node.right)
            
            nodes = nodes[limit:]
        
        return levels
