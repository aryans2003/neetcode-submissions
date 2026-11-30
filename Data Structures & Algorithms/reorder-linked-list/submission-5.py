# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        # split the list
        slow, fast, slow_prev = head, head, None
        while fast and fast.next:
            slow_prev = slow
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next
        slow.next = None
        
        # slow now contains the beginning of the second list
        # reverse it now
        currN, prevN = second, None
        while currN:
            # store next node
            nextN = currN.next
            # move next node to prev node
            currN.next = prevN
            # move prevN forward
            prevN = currN
            # move currN forward
            currN = nextN
        # prevN now contains the beginning of the second list, reversed

        # now we just want to merge it
        # get heads
        curr1 = head
        curr2 = prevN
        while curr2 and curr1:
            # store next values
            next1 = curr1.next
            next2 = curr2.next

            # set curr1.next to curr2 (insert curr2 node)
            curr1.next = curr2
            # set curr2's next to curr1's next
            curr2.next = next1

            # advance
            curr1 = next1
            curr2 = next2
