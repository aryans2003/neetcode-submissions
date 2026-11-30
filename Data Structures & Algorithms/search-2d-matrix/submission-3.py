class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low, high = 0, (len(matrix) * len(matrix[0]) - 1) 
        while(low <= high):
            mid_idx = low + (high - low) // 2
            mid_row = mid_idx // len(matrix[0])
            mid_col = mid_idx % len(matrix[0])
            if(matrix[mid_row][mid_col] == target):
                return True
            elif(matrix[mid_row][mid_col] > target):
                # search left side
                high = mid_idx - 1
            elif(matrix[mid_row][mid_col] < target):
                low = mid_idx + 1
        return False