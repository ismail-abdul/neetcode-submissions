# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque
class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str

        # instead of the typical 2*index + 1|2, maybe we can add a slight alteration, where we just record where the left & right nodes are stored i.e.

        (val,left index, right index), (,,), (,,), (,,), (,,), (,,), (,,), (,,) 

        This could be improved by using a more efficient string building methodology, and avoiding f-strings were possible
        """
        string = []
        def denseBFS(node):
            nodes = deque([root])
            maxlen = len(nodes)
            exhausted = False

            while not exhausted: 
                exhausted = True
                curlen = len(nodes)
                for _ in range(curlen):
                    node = nodes.popleft()
                    ptr = curlen

                    if node is not None:
                        exhausted = False
                        elem = f"{node.val}|"
                        # check l and r
                        # add l and r indices to the elem string
                        if node.left:
                            elem += f"{maxlen}|"
                            maxlen += 1
                            nodes.append(node.left)
                        else:
                            elem += "|"
                        
                        if node.right:
                            elem += f"{maxlen}"
                            maxlen += 1
                            nodes.append(node.right)

                        # add elem string to string array
                        nonlocal string
                        string.append(elem)
                
        # end function
        denseBFS(root)
        # print(string)
        return ','.join(string)

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """

        nodes = data.split(",")
        if nodes and nodes[-1] == "":
            nodes = nodes[:-1]
        # print(f'nodes: {nodes}')
        
        def treeify(index: int):
            if index >= len(nodes):
                return 
            record = nodes[index]
            val, li, ri = record.split("|")
            node = TreeNode(val)
            if li != "":
                l = treeify(int(li))
                node.left = l

            if ri != "":
                r = treeify(int(ri))
                node.right = r
            
            return node
            
        
        return treeify(0)
        


# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))