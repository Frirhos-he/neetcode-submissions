class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        def dfs(grid: List[List[int]], i: int, j: int) -> int:
            
            if grid[i][j] == 0 or grid[i][j] == -1:
                return 0
            
            directions = [(0,1), (1,0), (-1,0), (0,-1)]
            len_row = len(grid)
            len_col = len(grid[0])
            
            grid[i][j] = -1
            area = 1
            
            for row, col in directions:
                new_i = i + row
                new_j = j + col
                if 0 <= new_i < len_row and 0 <= new_j < len_col and grid[new_i][new_j] != 0 and grid[new_i][new_j] != -1: 
                    area += dfs(grid, new_i, new_j)
                    print(area)
            return area
        
        max_area = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == 1:
                    current_island_area = dfs(grid, row, col)
                    max_area = max(current_island_area, max_area)
        return max_area