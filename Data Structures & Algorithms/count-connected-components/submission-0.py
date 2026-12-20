class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        ## 36
        graph = {i: [] for i in range(n)}
        for node_a, node_b in edges:
            graph[node_a].append(node_b)
            graph[node_b].append(node_a)
        
        visited = set()
        def dfs(node, neighbours):
            visited.add(node)
            for neighbour in neighbours:
                if neighbour not in visited:
                    dfs(neighbour, graph[neighbour])
            return
            
        graphs = 0
        for node, neighbours in graph.items():
            if node not in visited:
                graphs += 1
                dfs(node, neighbours)
        return graphs