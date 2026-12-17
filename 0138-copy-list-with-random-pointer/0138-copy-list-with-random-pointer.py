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
            return head
        
        clone = {}
        curr = head
        while curr:
            clone[curr] = Node(curr.val)
            curr = curr.next
        
        curr = head
        while curr:
            clone[curr].next = clone.get(curr.next)
            clone[curr].random = clone.get(curr.random)
            curr = curr.next
        
        return clone[head]
