class Solution:
    def solve(self,current_row,current_col, m, n, grid):
        if current_row >= m or current_col >= n or current_row < 0 or current_col < 0 or grid[current_row][current_col] == 0 or grid[current_row][current_col] == -1:
            return 0
        grid[current_row][current_col] = -1
        return (1 + self.solve(current_row-1,current_col,m,n,grid) + self.solve(current_row,current_col-1,m,n,grid) + self.solve(current_row+1,current_col,m,n,grid) + self.solve(current_row,current_col+1,m,n,grid))
        
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        max_area_of_island = 0
        for row in range(m):
            for col in range(n):
                if grid[row][col] == 1:
                    area = self.solve(row,col,m,n,grid)
                    max_area_of_island = max(area,max_area_of_island,area)
        return max_area_of_island

        