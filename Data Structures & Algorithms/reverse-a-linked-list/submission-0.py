# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        rev = None
        while head != None:
            new_node = ListNode()
            new_node.val = head.val
            new_node.next = rev
            head = head.next
            rev = new_node
        
        return rev


