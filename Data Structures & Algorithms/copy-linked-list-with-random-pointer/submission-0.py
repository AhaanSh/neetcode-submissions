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
        nodes = {None: None} #old to new 
        curr = head 
        while curr:
            newNode = Node(curr.val)
            nodes[curr] = newNode 
            curr = curr.next
        
        curr = head
        while curr: 
            copy = nodes[curr]
            copy.next = nodes[curr.next]
            copy.random = nodes[curr.random]
            curr = curr.next
        
        return nodes[head]
        




        