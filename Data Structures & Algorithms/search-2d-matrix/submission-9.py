class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low, high = 0, len(matrix[0]) * len(matrix) - 1
        while low <= high:
            mid_idx = low + (high - low) // 2
            mid_row = mid_idx // len(matrix[0])
            mid_col = mid_idx % len(matrix[0])
            val = matrix[mid_row][mid_col] 
            if val == target:
                return True
            elif val > target:
                high = mid_idx - 1
            else:
                low = mid_idx + 1
        return False
                