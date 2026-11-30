class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows_set = [set() for _ in range(9)]
        cols_set = [set() for _ in range(9)]
        boxes_set = [set() for _ in range(9)]

        rows, cols = len(board), len(board[0])
        for r in range(rows):
            for c in range(cols):
                val = board[r][c]
                if val == '.':
                    continue
                boxes_idx = (r // 3) * 3 + (c // 3)
                if val in rows_set[r] or val in cols_set[c] or val in boxes_set[boxes_idx]:
                    return False
                rows_set[r].add(val)
                cols_set[c].add(val)
                boxes_set[boxes_idx].add(val)
        return True