# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict
class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        tree_hashes: dict[int, tuple] = defaultdict(set)
        final_val: Optional[tuple] = None

        def build_hash_table(node: Optional[TreeNode]) -> int:
            nonlocal tree_hashes
            if node is None:
                return None
            # Hash a subtree starting at the leaf nodes (post-order depth first traversal).
            lh, rh = build_hash_table(node.left), build_hash_table(node.right)
            # key: the hash, val: the tuple of stuff from before
            val = (node.val, lh, rh)
            key = hash(val)
            tree_hashes[key].add(val)
            return key
        
        build_hash_table(root)
        
        def get_node_hash(node: Optional[TreeNode]):
            nonlocal final_val
            if node is None:
                return None
            lh, rh = get_node_hash(node.left), get_node_hash(node.right)
            val = (node.val, lh, rh)
            key = hash(val)
            final_val = val
            return key

        # Find a subRoot
        key = get_node_hash(subRoot)
        matches = tree_hashes[key]
        return any([val == final_val for val in matches])
        

        

    
        # How can I complete thsi in O(n)?
        """
        We need to see each node a maximum of k times where k is a constant integer
        This could be achieved by... identifying all the nodes where
        root.val == subRoot.val. 

        So as we explote the main tree, we need to be building a knowledge base of each subtree. We want to be able to match the subRoot to a given node in O(1), but saying that is a very idealistic view of how the solution will work. 

        Regardless, let's try. 

        My inuition says we should try to work backwards from the bottom of the tree upwards. 

        Test the leaf nodes, then test the parents. In general, test a node, then test it's parents, given you know the structure of the subtrees. 

        I think what I'm describing is essentially a hashing method. I think we'll have to consume some memory to hash up. Maybe a hash function: node -> arr or :node -> str. 

        But also, structuring the data that you lookup needs to be fast as well. 
        
        Keep in mind, that adjacent subtrees are completely distinct from each other.

        """
        
        