# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find middle and split list
        slow, fast, slow_prev = head, head, None
        while fast and fast.next:
            slow_prev = slow
            slow = slow.next
            fast = fast.next.next
        currN = slow.next # head of 2nd list is slow pointer
        slow.next = None

        # reverse 2nd list
        prevN = None
        while currN:
            nextN = currN.next
            currN.next = prevN
            prevN = currN
            currN = nextN
        # prevN is now head of reversed second list

        curr1, curr2 = head, prevN
        while curr2:
            next1, next2 = curr1.next, curr2.next
            curr1.next = curr2
            curr2.next = next1
            if curr1:
                curr1 = next1
            if curr2:
                curr2 = next2
        return None