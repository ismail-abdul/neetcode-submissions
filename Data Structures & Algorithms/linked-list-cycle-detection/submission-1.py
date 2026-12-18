# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        table = {}
        while head != None:
            if table.get(head, None) is None:
                table[head] = True
                head = head.next
            else:
                return True
        return False