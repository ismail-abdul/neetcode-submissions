# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        ptr1, ptr2 = l1, l2
        prev = ListNode(0, ptr1)
        carry = 0

        # go through doing both pointers.
        while ptr1 != None and ptr2 != None:
            total = ptr1.val + ptr2.val + carry
            ptr1.val = total % 10 
            ptr2.val = total % 10
            carry = total // 10

            ptr1 = ptr1.next
            ptr2 = ptr2.next
            prev = prev.next

        # need dummy ptr to track the behind as well :(
        if ptr1 is None and ptr2 is None:
            if carry != 0:
                prev.next = ListNode(carry)
            return l1
        elif ptr2 is None:
            pass
        else:
            ptr1 = ptr2
            l1 = l2
        
        while ptr1 is not None and carry != 0:
            total = ptr1.val + carry
            carry = total // 10
            ptr1.val = total % 10

            if ptr1.next is None and carry != 0:
                ptr1.next = ListNode(carry, None)
                return l1
            
            ptr1 = ptr1.next
        
        return l1