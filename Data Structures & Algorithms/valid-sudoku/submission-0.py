class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # each row must contain the digits 1-9 without duplicates
        row_check = {i: set() for i in range(9)} # empty single list set with 9 keys (0 to 8)
        column_check = {j: set() for j in range(9)} # empty single list set with 9 keys (0 to 8)
        subbox_check = {(r, c): set() for r in range(3) for c in range(3)} # empty double list set with 9 keys: (0-2)(0-2)
        for i, row in enumerate(board): # loop thru rows
            for j, column in enumerate(row): # loop thru cols
                # each row or col must contain digits 1-9 without duplicates
                # each of 9 subboxes of grid must contain 1-9 without duplicates
                if column != ".": # check if cell is not empty
                    # check row
                    if column in row_check[i]:
                        return False
                    else:
                        row_check[i].add(column)
                    # check column
                    if column in column_check[j]:
                        return False
                    else:
                        column_check[j].add(column)

                    # checking subboxes
                    # 9 subboxes of size 3x3
                    subbox = (i // 3, j // 3) # build subbox by integer division (//) by 3 to group rows and columns into chunks of size 3
                    if column in subbox_check[subbox]:
                        return False
                    else:
                        subbox_check[subbox].add(column)
        return True

