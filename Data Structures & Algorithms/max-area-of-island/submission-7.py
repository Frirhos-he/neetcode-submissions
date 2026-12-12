
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        directions = [(0,1), (1,0), (-1,0), (0,-1)]

        def dfs(i, j):

            if (i < 0 or i >= ROWS or
                j < 0 or j >= COLS or
                grid[i][j] != 1):
                return 0

            grid[i][j] = -1

            area = 1

            for row, col in directions:
                area += dfs(i + row, j + col)

            return area

        max_area = 0

        for i in range(ROWS):
            for j in range(COLS):

                if grid[i][j] == 1:
                    current_area = dfs(i, j)
                    max_area = max(max_area, current_area)

        return max_area
