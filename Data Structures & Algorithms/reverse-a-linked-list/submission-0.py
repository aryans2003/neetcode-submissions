# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # [0, 1, 2, 3]
        # [3, 2, 1, 0]

        # in the case that there is nothing in the linked list
        if head is None:
            return None

        # get previous Node, initially set to 'null'
        # get current node, points to head
        prevNode, currNode = None, head

        # loop thru the linked list... while(currNode):
        while(currNode):
           # store next node
           nextNode = currNode.next
           # reverse link (next becomes previous node head)
           currNode.next = prevNode
           # move previous node forward
           prevNode = currNode
           # move current node forward
           currNode = nextNode
        # prevNode is new head of the list
        return prevNode
