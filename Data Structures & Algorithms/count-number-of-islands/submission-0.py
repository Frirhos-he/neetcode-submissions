from collections import deque
class Solution:
    def bfs(self,matrix: list[list[int]], start: tuple[int,int], visited:set[tuple[int,int]]):
        queue = deque([start])
        directions = {(0,1), (1,0), (0,-1), (-1,0)}
        cols = len(matrix[0])
        rows = len(matrix)
        while queue:
            row, col = queue.popleft()
            for dx, dy in directions:
                new_row = row + dx
                new_col = col + dy
                new_value = (new_row,new_col)
                
                if new_value in visited:
                    continue
                    
                if (new_col >= 0 
                    and new_col < cols 
                    and new_row >= 0 
                    and new_row < rows
                    and matrix[new_row][new_col] == "1"
                ):
                    queue.append(new_value)
                    visited.add(new_value)
            print(bool(queue))
        return
        
    def numIslands(self, grid: List[List[str]]) -> int:
        
        visited = set()
        islands = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                position = (row,col)
                if grid[row][col] != "0" and position not in visited:
                    self.bfs(grid,position,visited)
                    islands+=1
        return islands