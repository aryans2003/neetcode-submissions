"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return
        nodes = {}
        curr1 = head
        while curr1:
            copy = Node(x = curr1.val)
            nodes[curr1] = copy
            curr1 = curr1.next
        curr2 = head
        while curr2:
            copied = nodes[curr2]
            copied.next = nodes.get(curr2.next)
            copied.random = nodes.get(curr2.random)
            curr2 = curr2.next
        return nodes[head]