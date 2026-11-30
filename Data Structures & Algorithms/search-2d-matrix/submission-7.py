class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left, right = 0, len(matrix) * len(matrix[0]) - 1
        while(left <= right):
            mid_idx = left + (right - left) // 2
            mid_row = mid_idx // len(matrix[0])
            mid_col = mid_idx % len(matrix[0])
            if matrix[mid_row][mid_col] == target:
                return True
            elif matrix[mid_row][mid_col] > target:
                right = mid_idx - 1
            else:
                left = mid_idx + 1
        return False