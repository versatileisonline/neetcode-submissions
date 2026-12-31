"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        seen = {}
        def dfs(root):
            # store the nodes with their cloned references...
            if root in seen:
                return seen[root]
            # create a node with the current node's value, this is a clone
            new = Node(root.val)
            seen[root] = new
            # now recursively go to the current node's neighbors and try to clone them first
            for neighbor in root.neighbors:
                # clone that neighbor
                # append the cloned neighbor to new.neighbors
                new.neighbors.append(dfs(neighbor))
            # after that we add their cloned node references to the current node's neighbors list
            return new

            # map the nodes to their cloned nodes 
        return dfs(node) if node else None

        
        
        