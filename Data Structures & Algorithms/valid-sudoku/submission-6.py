class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS, COLS = len(board), len(board[0])

        for r in range(ROWS):
            seen = set()
            for c in range(COLS):
                if board[r][c] == ".":
                    continue
                if board[r][c] in seen:
                    return False
                seen.add(board[r][c])

        for r in range(ROWS):
            seen = set()
            for c in range(COLS):
                if board[c][r] == ".":
                    continue
                if board[c][r] in seen:
                    return False
                seen.add(board[c][r])

        directions = [(0, 0), (3, 0), (6, 0), 
                    (0,3), (3,3), (6, 3),
                    (0,6), (3,6), (6,6)]
        
        for dStart, dEnd in directions:
            seen = set()
            for r in range(dStart, dStart+3):
                for c in range(dEnd, dEnd+3):
                    if board[r][c] == ".":
                        continue
                    if board[r][c] in seen:
                        return False
                    seen.add(board[r][c])

        return True



        