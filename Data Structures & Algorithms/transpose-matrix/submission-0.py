class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        R, C = len(matrix), len(matrix[0])
        res = [[0] * R for _ in range(C)]
        for row in range(R):
            for col in range(C):
                res[col][row] = matrix[row][col]
        return res