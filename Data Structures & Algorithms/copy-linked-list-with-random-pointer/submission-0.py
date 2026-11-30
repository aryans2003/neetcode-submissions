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
        # for every node, allocate new memory (new node)
        curr = head
        
        # First Pass: take each input node and create a deep copy of just the node
        # Also, create a hashmap to map the original node to the new node
        # add {None : None} to check if curr.next or curr.random is not None before looking in hashmap
        hashmap = {None : None} # map every old node to the copy of the new node
        while(curr):
            copy = Node(curr.val) # just the node
            hashmap[curr] = copy # map old to copy
            curr = curr.next # loop until all nodes

        # Second Pass: Use hashmap to map every old node to the new node
        curr = head
        while(curr):
            copy = hashmap[curr]
            copy.next = hashmap[curr.next]
            copy.random = hashmap[curr.random]
            curr = curr.next

        return hashmap[head] # head of original linked list is mapped to head of new linked list
        