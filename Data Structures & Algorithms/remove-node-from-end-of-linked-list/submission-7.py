# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return
        dummy = ListNode(0)
        dummy.next = head
        slow, fast = dummy, dummy
        # move fast ptr 'n + 1' steps ahead
        for _ in range(n + 1):
            fast = fast.next
        # now increment by 1 until fast is gone
        while fast:
            slow = slow.next
            fast = fast.next
        # now remove slow.next
        slow.next = slow.next.next
        return dummy.next