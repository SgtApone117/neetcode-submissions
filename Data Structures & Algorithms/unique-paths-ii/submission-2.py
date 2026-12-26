class Solution:
    def solve(self, current_row, current_col, obstacleGrid, memo):
        if current_row >= len(obstacleGrid) or current_col >= len(obstacleGrid[0]) or obstacleGrid[current_row][current_col] == 1 or obstacleGrid[current_row][current_col] == -1:
            return 0
        if memo[current_row][current_col] != -1:
            return memo[current_row][current_col]
        if current_row == len(obstacleGrid) - 1 and current_col == len(obstacleGrid[0]) - 1:
            return 1
        count = 0
        temp = obstacleGrid[current_row][current_col]
        obstacleGrid[current_row][current_col] = -1
        count += self.solve(current_row+1, current_col, obstacleGrid, memo)
        count += self.solve(current_row, current_col+1, obstacleGrid, memo)
        obstacleGrid[current_row][current_col] = temp
        memo[current_row][current_col] = count
        return memo[current_row][current_col]
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        memo = [[-1] * len(obstacleGrid[0]) for _ in range(len(obstacleGrid))]
        return self.solve(0, 0, obstacleGrid, memo)