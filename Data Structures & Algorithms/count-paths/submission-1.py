class Solution:
    def solve(self, current_row, current_col, memo):
        if current_row == 0 and current_col == 0:
            return 1
        if current_row < 0 or current_col < 0:
            return 0
        if memo[current_row][current_col] != -1:
            return memo[current_row][current_col]
        down = self.solve(current_row-1, current_col, memo)
        right = self.solve(current_row, current_col-1, memo)
        memo[current_row][current_col] = down + right
        return memo[current_row][current_col]
    def uniquePaths(self, m: int, n: int) -> int:
        memo = [[-1 for _ in range(n)] for _ in range(m)]
        return self.solve(m-1,n-1, memo)
        