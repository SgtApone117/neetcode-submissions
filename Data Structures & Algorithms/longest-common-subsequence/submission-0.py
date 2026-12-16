class Solution:
    def solve(self, str1, str2, idx1, idx2,memo):
        if idx1 < 0 or idx2 < 0:
            return 0
        if memo[idx1][idx2] != -1:
            return memo[idx1][idx2]
        if str1[idx1] == str2[idx2]:
            memo[idx1][idx2] = 1 + self.solve(str1,str2,idx1-1,idx2-1,memo)
        else:
            memo[idx1][idx2] = max(self.solve(str1,str2, idx1-1,idx2, memo), self.solve(str1,str2,idx1,idx2-1, memo))
        return memo[idx1][idx2]
        
    def longestCommonSubsequence(self, str1: str, str2: str) -> int:
        m = len(str1)
        n = len(str2)
        memo = [[-1] * n for _ in range(m)]
        return self.solve(str1,str2,m-1,n-1, memo)
        
        