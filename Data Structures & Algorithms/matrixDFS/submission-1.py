class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def solve(current_row,current_col):
            if current_row >= m or current_col >= n or current_row < 0 or current_col < 0 or grid[current_row][current_col] == 1 or grid[current_row][current_col]:
                return 0
            
            if current_row == m-1 and current_col == n-1:
                return 1
            grid[current_row][current_col] = -1
            count = 0
            count += solve(current_row-1,current_col)
            count += solve(current_row,current_col-1)
            count += solve(current_row+1,current_col)
            count += solve(current_row,current_col+1)
            grid[current_row][current_col] = 0
            return count
        count = solve(0,0)
        return count