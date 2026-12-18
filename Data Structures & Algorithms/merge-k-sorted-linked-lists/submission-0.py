# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0: return 

        topk = [(lists[i].val, i) for i in range(len(lists)) if lists[i]]
        heapq.heapify(topk)
        blank = ListNode()
        head = blank # reposition nodes ahead of this one, then shift the head pointer
        

        while len(topk) > 0:
            elem = heapq.heappop(topk) # pop from heap
            node = lists[elem[1]] # acquire next larest node

            # insert node
            head.next = node # append to resulting linked list
            head = head.next # advance head pointer
            lists[elem[1]] = node.next # advance lists[i] pointer
            node = lists[elem[1]]

            # update heap
            if node:
                rep = (node.val, elem[1])
                heapq.heappush(topk, rep)
                # get some efficiency gains by using combo methods in the lib
        
        return blank.next



"""
Let one list be the resultant list.
To merge nodes into new list, just change their next pointers as needed.
To choose the min node, maintain an ordered collection of the current nodes in consideration.
Every time a node is merged into the list, replace the node with it's next (if available).
"""