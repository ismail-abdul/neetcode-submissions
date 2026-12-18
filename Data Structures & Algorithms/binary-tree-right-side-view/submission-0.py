# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """ Solution: Search right-wards until you can't anymore. 
        Just BFS but right biased. Ensure you are exceeding the righmost maximum depth to be recorded. 

        Instead, you can continually try to travel down and then right. 
        """
        if root is None:
            return []        
        nodes = deque([root])
        rsv = []

        while nodes:
            # capture RSV for current depth
            rsv.append(nodes[-1])
            curlen = len(nodes)

            # update nodes list
            for i in range(curlen):
                node = nodes[i]
                if node.left: 
                    nodes.append(node.left)
                if node.right: 
                    nodes.append(node.right)
            
            for i in range(curlen): 
                nodes.popleft()

        return [node.val for node in rsv]
        # return [node.val for val in rsv]





