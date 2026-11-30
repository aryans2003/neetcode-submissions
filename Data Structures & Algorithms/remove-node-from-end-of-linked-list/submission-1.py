# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # set a left ptr to the beginning of the list
        # set a right ptr to n steps ahead of left (beginning) ptr
        # shifting each by one, once right hits null, left hits the node that we want to del

        # if length of linked list == n, we return the head
        curr = head
        count = 0
        while(curr):
            count += 1
            curr = curr.next

        # if we return the head just return head.next
        if(count == n):
            return head.next


        left = head
        right = head
        for i in range(n):
            right = right.next
        
        prev = None

        while(right):
            prev = left
            left = left.next
            right = right.next
        
        # once right is null...
        # left should now point to the node we want to delete
        # prev points to the node before the one we want to delete

        # now for the deletion:
        # get the next pointer
        nextPtr = left.next
        # set the next of the previous to point to the next pointer
        prev.next = nextPtr

        return head # return head of list
        


