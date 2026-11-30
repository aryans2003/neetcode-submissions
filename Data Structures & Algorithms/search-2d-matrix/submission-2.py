class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # treat 2D array as 1D array: 0 to (m * n - 1)
        low = 0
        high = len(matrix) * len(matrix[0]) - 1

        while(low <= high):
            mid_index = low + (high - low) // 2
            # convert mid_index to 2D coordinates
            mid_row = mid_index // len(matrix[0])
            mid_col = mid_index % len(matrix[0])
            # implement bin search
            if(matrix[mid_row][mid_col] == target):
                return True
            elif(matrix[mid_row][mid_col] > target):
                high = mid_index - 1
            elif(matrix[mid_row][mid_col] < target):
                low = mid_index + 1
        return False
            