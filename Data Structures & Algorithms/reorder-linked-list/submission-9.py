# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast, slow_prev = head, head, None
        while fast and fast.next:
            slow_prev = slow
            slow = slow.next
            fast = fast.next.next
        head1 = slow.next
        slow.next = None
        currN, prevN = head1, None
        while currN:
            nextN = currN.next
            currN.next = prevN
            prevN = currN
            currN = nextN
        curr1, curr2 = head, prevN
        while curr2 and curr1:
            next1, next2 = curr1.next, curr2.next
            curr1.next = curr2
            curr2.next = next1
            if curr1:
                curr1 = next1
            if curr2:
                curr2 = next2
        return