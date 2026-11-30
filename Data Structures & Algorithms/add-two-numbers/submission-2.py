# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # create new singly-linked list for output
        linkedListSum = ListNode()
        # get curr node to point to that
        curr = linkedListSum
        # set prev node to none for tracking prev node
        prev_node = None
        # set carry for addition 
        carry = 0
        # L1 and L2 pointers to both lists, respectively
        l1_ptr = l1
        l2_ptr = l2
        
        # While either list has nodes, or there is a carry
        while(l1_ptr or l2_ptr or carry):
            # extract values
            if(l1_ptr):
                val1 = l1_ptr.val
            else:
                val1 = 0
            if(l2_ptr):
                val2 = l2_ptr.val
            else:
                val2 = 0
            # compute total
            total = val1 + val2 + carry
            # floor division (will be 0 if no carry, 1 if carry)
            carry = total // 10
            # compute the single digit sum
            curr.val = total % 10

            # prepare next node only if more to process
            # more to process if we have more nodes in l1 or l2
            # or we have a carry
            if l1_ptr or l2_ptr or carry:
                # create dummy node
                dummy = ListNode()
                # set next node to that dummy empty node
                curr.next = dummy
                # set previous to curr
                prev_node = curr
                # move curr to next
                curr = curr.next
            else:
                # no more nodes, no carry, no new dummy node
                # just update previous node
                prev_node = curr
            
            # update list pointers
            if(l1_ptr):
                l1_ptr = l1_ptr.next
            if(l2_ptr):
                l2_ptr = l2_ptr.next
            
        # unlink extra node if it exists
        if prev_node and prev_node.next:
            prev_node.next = None

        # return new list
        return linkedListSum