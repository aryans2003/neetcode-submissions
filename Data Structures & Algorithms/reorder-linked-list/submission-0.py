# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Given: Head of singly linked list

        # length = n
        #[0, n-1, 1, n-2, 2, n-3]

        # find middle of the linked list using slow, fast ptr technique
        curr = head
        slow = curr
        fast = curr
        while(fast and fast.next):
            slow = slow.next
            fast = fast.next.next
        # now, slow points to middle node

        # reverse second half of the list
        prev = None
        curr_reversed = slow.next
        while(curr_reversed):
            nextNode = curr_reversed.next   # store next node
            curr_reversed.next = prev       # reverse pointer
            prev = curr_reversed            # move prev forward
            curr_reversed = nextNode        # advance curr_reversed <-- THIS WAS MISSING
        slow.next = None # split list into two

        # merge the other two halves
        first, second = head, prev
        while second:
            temp1 = first.next
            temp2 = second.next
            
            first.next = second
            second.next = temp1
            
            first = temp1
            second = temp2

        




    

        
        




        
