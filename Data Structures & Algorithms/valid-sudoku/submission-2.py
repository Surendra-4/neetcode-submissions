class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])
        row_sets = [set() for _ in range(rows)]
        col_sets = [set() for _ in range(cols)]
        box_sets = [set() for _ in range((rows//3) * (cols//3))]

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == '.':
                    continue
                box = ((i//3) * 3 + (j//3))
                if board[i][j] in row_sets[i]:
                    return False
                if board[i][j] in col_sets[j]:
                    return False
                if board[i][j] in box_sets[box]:
                    return False

                row_sets[i].add(board[i][j])
                col_sets[j].add(board[i][j])
                box_sets[box].add(board[i][j])
        return True