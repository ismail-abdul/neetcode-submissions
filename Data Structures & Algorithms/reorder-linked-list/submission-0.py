# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        self.reorderList_recursive(head)
        
    
    def reorderList_recursive(self, head: Optional[ListNode]) -> None:
        start = head
        def func(ptr):
            if ptr.next != None and ptr.next.next != None:
                func(ptr.next)
            # Swap in end to next 
            nonlocal head
            if head == None or head.next == None:
                return
            ptr_plus = ptr.next
            ptr.next = None
            ptr_plus.next = head.next
            head.next = ptr_plus
            head = head.next.next
        
        func(head)