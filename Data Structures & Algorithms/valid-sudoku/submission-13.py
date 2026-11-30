class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])
        rows_set = [ set() for _ in range(rows)]
        cols_set = [ set() for _ in range(cols)]
        subbox_size = int(math.sqrt(rows))
        num_subboxes = (rows // subbox_size) * (cols // subbox_size)
        subbox_set = [set() for _ in range(num_subboxes)]
        for row in range(rows):
            for col in range(cols):
                cell = board[row][col]
                if cell == '.':
                    continue
                box_idx = ((row // subbox_size) * (cols // subbox_size)+ (col // subbox_size))
                if cell in rows_set[row] or cell in cols_set[col] or cell in subbox_set[box_idx]:
                    return False
                else:
                    rows_set[row].add(cell)
                    cols_set[col].add(cell)
                    subbox_set[box_idx].add(cell)
        return True