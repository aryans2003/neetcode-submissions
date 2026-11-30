# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find middle and split
        slow, fast, slow_prev = head, head, None
        while fast and fast.next:
            slow_prev = slow
            slow = slow.next
            fast = fast.next.next
        head1 = slow.next
        slow.next = None
        # slow is now head of the 2nd list
        # reverse slow
        currN, prevN = head1, None
        while currN:
            # store nextN
            nextN = currN.next
            # reverse
            currN.next = prevN
            # move prevN forward
            prevN = currN
            # move currN forward
            currN = nextN
        # merge
        curr1, curr2 = head, prevN
        while curr2:
            next1, next2 = curr1.next, curr2.next
            curr1.next = curr2
            curr2.next = next1
            curr1 = next1
            curr2 = next2