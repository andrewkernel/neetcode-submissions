class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows, cols = len(board), len(board[0])

        for r in range(rows):
            seen = set()
            for c in range(cols):
                if board[r][c] == ".":
                    continue
                if board[r][c] in seen:
                    return False
                seen.add(board[r][c])

        for r in range(rows):
            seen = set()
            for c in range(cols):
                if board[c][r] == ".":
                    continue
                if board[c][r] in seen:
                    return False
                seen.add(board[c][r])
            
        check = [(0,0), (3, 0), (6,0),
        (0,3), (3,3), (6,3),
        (0,6), (3,6), (6,6)]

        for startR, startC in check:
            seen = set()
            for r in range(startR, startR+3):
                for c in range(startC, startC+3):
                    if board[c][r] == ".":
                        continue
                    if board[c][r] in seen:
                        return False
                    seen.add(board[c][r])
        return True
        
        