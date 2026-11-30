# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Givens: head - beginning of linked list
        # Return: true iff cycle
        # cycle - one node in the list that can be visited again by following nex tpointer
        # index determines the index of the beginninng of the cycle, if exists

        # use slow and fast pointers -- Floyd's algorithm
        # start two pointers slow and fast from the head of the linked list
        # move slow one node at a time and fast two nodes at a time
        # if there is a loop, they will definitely meet
        slow = fast = head

        while(fast and fast.next):
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return True
        return False