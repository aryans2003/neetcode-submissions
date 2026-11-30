class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        low, high = 0, rows * cols - 1
        while low <= high:
            mid = low + (high - low) // 2
            mid_row = mid // cols
            mid_col = mid % cols
            curr_cell = matrix[mid_row][mid_col]
            if curr_cell == target:
                return True
            elif curr_cell > target:
                high = mid - 1
            else:
                low = mid + 1
        return False