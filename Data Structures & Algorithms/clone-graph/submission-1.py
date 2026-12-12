"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        node_val_visited = {}

        def dfs(node):
            if node.val in node_val_visited:
                return node_val_visited.get(node.val)
            
            current_node = Node(node.val)
            node_val_visited[node.val] = current_node

            for neighbor in node.neighbors:
                current_node.neighbors.append(dfs(neighbor))
            return current_node
            
        return dfs(node) if node else None
        