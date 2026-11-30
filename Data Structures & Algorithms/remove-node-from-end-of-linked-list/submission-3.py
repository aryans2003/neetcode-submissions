# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # using fast, slow pointers technique
        # but instead of fast going by 2 and slow by 1
        # fast starts at n + 1, slow starts and 0 and increment both by 1
        # setup dummy node properly
        dummy = ListNode(0)
        dummy.next = head
        slow, fast = dummy, dummy

        for _ in range(n + 1):
            fast = fast.next
        
        # now, we use slow, fast pointer technique but both step by 1
        # to maintain 0 to n + 1 window size
        while fast:
            slow = slow.next
            fast = fast.next
        # so now, slow points to JUST BEFORE the element you want to delete
        # so we can just set slow.next to slow.next.next
        # effectively skipping the element we want to delete
        slow.next = slow.next.next

        return dummy.next # dummy just a helper node
        # we made its next point to head