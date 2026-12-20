
class Solution:
    class Node:
        def __init__(self, key: int) -> None:
            self.key = key
            self.neighbours: List[Solution.Node] = []

    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        ## valid tree the one with no cycles and all reachable nodes
        if len(edges) != n - 1:
            return False
        graph = {i: self.Node(i) for i in range(n)}
        for a, b in edges:
            node_a = graph[a]
            node_b = graph[b]

            node_a.neighbours.append(node_b)
            node_b.neighbours.append(node_a)
            


        
        visited = set()

        def has_cycle(node: Node, parent: int):
            visited.add(node.key)
            for neighbour in node.neighbours:
                if neighbour.key not in visited:
                    if has_cycle(neighbour, node.key):
                        return True
                elif neighbour.key != parent:
                    return True
            return False


        if has_cycle(graph[0], -1):
            return False
 
        return len(visited) == n


