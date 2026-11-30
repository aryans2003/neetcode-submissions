# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        l1_head, l2_head, carry = l1, l2, 0
        dummy = node = ListNode(0)
        while l1_head or l2_head or carry:
            v1 = l1_head.val if l1_head else 0
            v2 = l2_head.val if l2_head else 0

            sums = (v1 + v2 + carry) % 10
            carry = (v1 + v2 + carry) // 10

            node.next = ListNode(sums)

            node = node.next
            if l1_head:
                l1_head = l1_head.next
            if l2_head:
                l2_head = l2_head.next
        return dummy.next