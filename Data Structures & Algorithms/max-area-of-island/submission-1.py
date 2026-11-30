from collections import deque

class Solution:
    def bfs(self,grid: list[list[int]], visited: set[tuple[int, int]], index: tuple[int,int]):
        area = 1
        queue = deque([index])
        direction = {(0,1), (1,0), (-1,0), (0,-1)}
        rows = len(grid)
        cols = len(grid[0])

        while queue:
            row, col = queue.popleft()
            for dx, dy in direction:
                new_row = row + dx
                new_col = col + dy
                new_pos = (new_row, new_col)
                if 0 <= new_col < cols and 0 <= new_row < rows and grid[new_row][new_col] and (new_row,new_col) not in visited:
                    queue.append(new_pos)
                    visited.add(new_pos)
                    area+=1
        return area

    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        max_area = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                new_pos = (row,col)
                if grid[row][col] == 1 and new_pos not in visited:
                    visited.add(new_pos)
                    island_area = self.bfs(grid, visited, new_pos)
                    max_area = max(max_area, island_area)
        return max_area

