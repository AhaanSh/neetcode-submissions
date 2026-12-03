class Node: 
        def __init__(self, key, val):
            self.val = val
            self.key = key
            self.prev = self.next = None
        
class LRUCache: 

    def __init__(self, capacity: int):
        self.dictionary = {}
        self.cap = capacity
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left 

    def remove(self, node):
        prev, after = node.prev, node.next
        prev.next = after
        after.prev = prev
    
    def insert(self, node):
        prev, after = self.right.prev, self.right
        prev.next = after.prev = node
        node.next = after
        node.prev = prev

    def get(self, key: int) -> int:
        if key in self.dictionary: 
            self.remove(self.dictionary[key])
            self.insert(self.dictionary[key])
            return self.dictionary[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.dictionary: 
            self.remove(self.dictionary[key])
    
        self.dictionary[key] = Node(key, value)
        self.insert(self.dictionary[key])
        
        if len(self.dictionary) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.dictionary[lru.key]

        
