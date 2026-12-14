class Solution:
    def can_place(self, board, row, col):
        r,c = row,col

        while r >= 0 and c >= 0:
            if board[r][c] == 'Q':
                return False
            r -= 1
            c -= 1
        r,c = row, col

        while r >= 0:
            if board[r][c] == 'Q':
                return False
            r -= 1
        r,c = row,col
        while r >= 0 and c < len(board[0]):
            if board[r][c] == 'Q':
                return False
            r -= 1
            c += 1
        return True

    def backtrack(self, row, result, board):
        if row == len(board):
            result.append(["".join(r) for r in board])
            return
        
        for col in range(len(board[0])):
            if self.can_place(board,row,col):
                board[row][col] = 'Q'
                self.backtrack(row+1,result,board)
                board[row][col] = '.'
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        board = [['.' for _ in range(n)] for _ in range(n)]
        self.backtrack(0, result, board)
        return result