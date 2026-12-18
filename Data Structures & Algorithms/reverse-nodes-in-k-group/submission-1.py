# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        remainder = 0
        ptr = head
        while ptr:
            remainder += 1
            ptr = ptr.next
        
        finalhead = None # return value
        prevtail = None # tail of previous group post-reversal

        while remainder >= k: # reverse the first k nodes
            # treat head variable on a per-group basis (pre-reversal)
            slow, mid = head, head.next
            remainder -= k
            n = 0

            while n < k-1: # 3-node scheme for edge reversal
                fast = mid.next
                mid.next = slow

                slow = mid
                mid = fast
                n += 1

            if prevtail:
                prevtail.next = slow # link end of prev group to start of new group
            else:
                finalhead = slow
            
            prevtail = head
            head.next = mid # link kth node in curr group into next group 
            head = head.next # head.next == fast == start of next group
            
        # END WHILE     

        return finalhead

