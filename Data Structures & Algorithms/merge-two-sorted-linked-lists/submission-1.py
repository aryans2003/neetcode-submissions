# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # final, merged sorted list
        list_sorted = ListNode()
        # current node points to sorted list
        curr = list_sorted
        
        # loop thru both lists, pick smaller node each time
        while list1 and list2:
            # if list1's value <= list 2's value
            if list1.val <= list2.val:
                # set the current node's next to list1 node
                curr.next = list1
                # move list1 to next value
                list1 = list1.next
            else:
                # set current node's next to list2 node
                curr.next = list2
                # move list2 to next value
                list2 = list2.next
            curr = curr.next
        
        # after one list runs out, append the remainder of the other list
        if list1:
            curr.next = list1
        else:
            curr.next = list2
        
        # return
        return list_sorted.next