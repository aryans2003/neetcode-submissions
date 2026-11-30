class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        
        for r in range(len(board)):
            for c in range(len(board)):
                val = board[r][c]
                if val == '.':
                    continue

                boxes_idx = (r // 3) * 3 + (c // 3)

                if val in rows[r] or val in cols[c] or val in boxes[boxes_idx]:
                    return False
                
                rows[r].add(val)
                cols[c].add(val)
                boxes[boxes_idx].add(val)
        return True