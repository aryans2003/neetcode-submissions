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
        hashmap = {}
        curr1 = head
        while curr1:
            copy = Node(curr1.val)
            hashmap[curr1] = copy
            curr1 = curr1.next
        curr2 = head
        while curr2:
            copied = hashmap[curr2]
            copied.next = hashmap.get(curr2.next, None)
            copied.random = hashmap.get(curr2.random, None)
            curr2 = curr2.next
        return hashmap[head]