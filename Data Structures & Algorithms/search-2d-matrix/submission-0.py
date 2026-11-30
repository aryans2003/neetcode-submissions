class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low_row, high_row = 0, len(matrix) - 1
        while(low_row <= high_row):
            mid_row = int(low_row + (high_row - low_row) / 2)
            low_col, high_col = 0, len(matrix[0]) - 1
            while(low_col <= high_col):
                mid_col = int(low_col + (high_col - low_col) / 2)
                print(matrix[mid_row][mid_col])
                if(matrix[mid_row][mid_col] == target):
                    return True
                elif(matrix[mid_row][mid_col] < target):
                    print('<')
                    low_col = mid_col + 1
                elif(matrix[mid_row][mid_col] > target):
                    print('>')
                    high_col = mid_col - 1
            if(matrix[mid_row][mid_col] == target):
                return True
            elif(matrix[mid_row][mid_col] < target):
                print('<')
                low_row = mid_row + 1
            elif(matrix[mid_row][mid_col] > target):
                print('>')
                high_row = mid_row - 1
        return False

