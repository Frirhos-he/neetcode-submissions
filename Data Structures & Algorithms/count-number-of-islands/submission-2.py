class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        def dfs (grid: List[List[int]], i: int, j: int):

            if grid[i][j] == '0' or grid[i][j] == '#':
                return 

            len_row = len(grid)
            len_col = len(grid[0])
            directions = [(0,1), (1,0), (-1,0), (0,-1)]
            grid[i][j] = '#'
            for row, col in directions:
                new_i = i + row
                new_j = j + col
                if 0 <= new_i < len_row and 0 <= new_j < len_col and grid[new_i][new_j] != '#' and grid[new_i][new_j] != '0':
                    dfs(grid, new_i, new_j)
            return 

        islands = 0  
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == "1":
                    islands += 1
                    dfs(grid, row, col)
        return islands