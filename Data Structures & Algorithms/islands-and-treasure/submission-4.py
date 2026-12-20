from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        directions = [
            (0,1),
            (1,0),
            (0,-1),
            (-1,0)
        ]
        x_len = len(grid)
        y_len = len(grid[0])

        def bfs(grid: List[List[int]]):
            q = deque()
            for x in range(x_len):
                for y in range(y_len):
                    if grid[x][y] == 0:
                        q.append((x, y))

            while q:
                pos_x, pos_y = q.popleft()
                distance = grid[pos_x][pos_y]
                for direction in directions:
                    new_x = pos_x + direction[0] 
                    new_y = pos_y + direction[1]
                    new_pos = (new_x, new_y)
                    
                    if (0 <= new_x < x_len and  
                        0 <= new_y < y_len and
                        grid[new_x][new_y] == INF):
                            grid[new_x][new_y] =  distance + 1
                            q.append(new_pos)
            return
        bfs(grid)
        return