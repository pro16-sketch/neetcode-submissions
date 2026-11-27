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
        
        new_dict = {}
        temp = head

        # First traversal: Create copies
        while temp != None:
            new_dict[temp] = Node(temp.val)
            temp = temp.next

        # Second traversal: Assign connections
        for old_node, new_node in new_dict.items():

            if old_node.next == None:
                new_node.next = None
            else:
                new_node.next = new_dict[old_node.next]

            if old_node.random == None:
                new_node.random = None
            else:
                new_node.random = new_dict[old_node.random]

        return new_dict[head] if head else None