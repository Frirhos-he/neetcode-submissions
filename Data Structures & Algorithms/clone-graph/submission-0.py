"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import deque

class Solution:

    def bfs(self, node: Node) -> Node:
        queue = deque([node])
        result = Node(node.val,[])
        new_dict : dict[int, Node] = {node.val : result}
        visited = set()

        while queue:
            current_node = queue.popleft()
            
            if current_node.val in visited:
                continue
            
            visited.add(current_node.val)
            new_node = new_dict.get(current_node.val) 
            
            for neighbor in current_node.neighbors:
                
                new_neighbor: Node
                if neighbor.val not in new_dict:
                    new_neighbor = Node(neighbor.val, [])
                    new_dict[neighbor.val] = new_neighbor
                else:
                    new_neighbor = new_dict[neighbor.val]

                new_node.neighbors.append(new_neighbor)
                queue.append(neighbor)
                
        return result


    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        return self.bfs(node)