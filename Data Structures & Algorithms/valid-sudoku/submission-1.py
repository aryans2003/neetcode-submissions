class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]  
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                val = board[r][c] # extract val
                if val == '.': # if it does not hold a value
                    continue # loop to next r,c
                # once we have val
                # map 3x3 grids to indices 0-8
                box_idx = (r // 3) * 3 + (c // 3)
                # r // 3 is row group (0,1,2 --> 0, 3,4,5 --> 1, 6,7,8 --> 2)
                # multiply row group by 3 to give a unique index 0-8 for each box
                # c // 3 is col group
                # if value is in set for either
                if val in rows[r] or val in cols[c] or val in boxes[box_idx]:
                    return False # false
                # add val to sets
                rows[r].add(val) 
                cols[c].add(val)
                boxes[box_idx].add(val)
        
        return True


