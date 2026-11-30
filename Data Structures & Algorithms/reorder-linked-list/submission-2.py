# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        # find the middle of list using the slow, fast pointers technique
        slow, fast, slow_prev = head, head, None
        while fast and fast.next:
            slow_prev = slow # key to splitting the list
            slow = slow.next
            fast = fast.next.next
        # to split into two halves, set slow_prev's next node to None
        if slow_prev:
            slow_prev.next = None
        
        # now slow is the beginning of the second half of the list
        # and we want to reverse slow
        currN, prevN = slow, None
        while(currN):
            nextN = currN.next # save next node
            currN.next = prevN # reverse pointer
            prevN = currN # move prev forward
            currN = nextN # move curr forward

        # prevN now is the head of the second half of the list reversed
        
        # and finally, we want to merge
        first, second = head, prevN
        while first and second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            if tmp1 is None:   # important safeguard
                break
            second.next = tmp1
            first, second = tmp1, tmp2
