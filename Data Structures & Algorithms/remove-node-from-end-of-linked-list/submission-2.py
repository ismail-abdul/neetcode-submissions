# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# reverse the list? no cus you'd have to reverse that bitch twice
# either stack approach, recurse directly, or count the list twice
#  get length of list
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        size = 0
        ptr = deepcopy(head)
        while ptr != None:
            size += 1
            ptr = ptr.next
        
        if size==1: return None
        if size == n: return head.next # remove first element

        print(f'size: {size}, n: {n}\n')
        ptr = head
        scout = ptr.next
        count = 1

        # get ptr to be target's penultimate
        while count < size-n:
            ptr = scout
            scout = scout.next
            count += 1
        ptr.next = ptr.next.next

        return head
        





