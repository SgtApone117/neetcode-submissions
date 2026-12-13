class Solution:
    def solve(self, n: int,memo) -> int:
        if n in memo:
            return memo[n]
        if n < 0:
            return 0
        if n == 1 or n == 0:
            return 1
        memo[n] = self.solve(n-1, memo) + self.solve(n-2,memo)
        return memo[n]
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 0
        memo = {}
        return self.solve(n,memo)