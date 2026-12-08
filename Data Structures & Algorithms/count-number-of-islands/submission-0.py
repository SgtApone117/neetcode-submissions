class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def solve(current_row, current_col):

            if current_row >= m or current_col >= n or current_row < 0 or current_col < 0 or grid[current_row][current_col] == "0" or grid[current_row][current_col] == "-1":
                return
            
            grid[current_row][current_col] = "-1"
            solve(current_row-1,current_col)
            solve(current_row,current_col-1)
            solve(current_row+1,current_col)
            solve(current_row,current_col+1)
        island = 0
        for row in range(m):
            for col in range(n):
                if grid[row][col] == "1":
                    solve(row,col)
                    island += 1
        return island
        