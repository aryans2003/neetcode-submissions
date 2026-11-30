class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # n * m - 1 --> rows * cols - 1
        low, high = 0, len(matrix) * len(matrix[0]) - 1

        while (low <= high):
            mid = low + (high - low) // 2
            mid_row = mid // len(matrix[0])
            mid_col = mid % len(matrix[0])
            if(matrix[mid_row][mid_col] == target):
                return True
            elif (matrix[mid_row][mid_col] > target):
                # if middle > target
                # find target in left side
                high = mid - 1
            else:
                low = mid + 1
        return False
