class Node:
    def __init__(self, key, value):
        self.key, self.value = key, value
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        # left is LRU, right is MRU
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next = self.right
        self.right.prev = self.left

    # helper function to remove from linked list  
    def remove(self, node):
        prev, nextN = node.prev, node.next
        prev.next, nextN.prev = nextN, prev
    # helper function to insert at right from linked list
    def insert(self, node):
        # right before right pointer
        prev, nextN = self.right.prev, self.right
        prev.next = nextN.prev = node
        node.next, node.prev = nextN, prev
    def get(self, key: int) -> int:
        if key in self.cache:
            # self.cache[key] returns Node
            # remove it from list then reinsert at right (MRU)
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache: # node alr exists in our list w/ same key-value
            # remove from list
            self.remove(self.cache[key])
        # create new node with key, vaalue
        self.cache[key] = Node(key, value)
        # doubly linked list --> insert into list
        self.insert(self.cache[key])

        if len(self.cache) > self.capacity:
            # remove from list and delete LRU from hashmap
            lru = self.left.next # always LRU
            self.remove(lru) # remove LRU
            del self.cache[lru.key] # delete lru from hashmap
        
