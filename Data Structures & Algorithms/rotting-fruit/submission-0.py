## 15 32
from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        directions = [
            (0,1),
            (1,0),
            (0,-1),
            (-1,0)
        ]
        q = deque()
        rows = len(grid)
        cols = len(grid[0])
        for x in range(rows):
            for y in range(cols):
                if grid[x][y] == 2:
                    q.append((x,y))
        print(q)
        min_value = 0
        while q:
            pos_x, pos_y = q.popleft()
            negative_distance = 0 if grid[pos_x][pos_y] == 2 else grid[pos_x][pos_y]
            for direction in directions:
                new_pos = (pos_x + direction[0], pos_y + direction[1])
                if (0 <= new_pos[0] < rows and
                    0 <= new_pos[1] < cols and
                    grid[new_pos[0]][new_pos[1]] == 1):
                        new_distance = negative_distance - 1
                        grid[new_pos[0]][new_pos[1]] = new_distance
                        min_value = min(min_value,new_distance)
                        print(min_value, new_distance)
                        q.append(new_pos)
        for x in range(rows):
            for y in range(cols):
                if grid[x][y] == 1:
                    return -1
        return min_value * -1


