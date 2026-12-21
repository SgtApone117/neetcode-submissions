class Solution:
    def solve(self,current_row,current_col,grid,row,col,visited):
        if current_row >= row or current_col >= col or current_row < 0 or current_col < 0 or grid[current_row][current_col] == 0 or visited[current_row][current_col] == True:
            return
        # mark them as visited
        visited[current_row][current_col] = True
        
        # up
        self.solve(current_row-1,current_col,grid,row,col,visited)
        # right
        self.solve(current_row,current_col+1,grid,row,col,visited)
        # down
        self.solve(current_row+1,current_col,grid,row,col,visited)
        # left
        self.solve(current_row,current_col-1,grid,row,col,visited)
    def numIslands2(self, n,m,A) -> List[int]:
        grid = [[0 for _ in range(m)] for _ in range(n)]
        # print(grid)
        result = []
        
        for items in A:
            visited = [[False for _ in range(m)] for _ in range(n)]
            m_row,m_col = items[0], items[1]
            grid[m_row][m_col] = 1
            # print(grid)
            islands = 0
            for row in range(n):
                for col in range(m):
                    if grid[row][col] == 1 and not visited[row][col]:
                        self.solve(row,col,grid,n,m,visited)
                        islands += 1
            # print(islands)
            result.append(islands)
        return result