class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i, row in enumerate(matrix):
            for col in row:
                low, high = 0, len(row) - 1
                while(low <= high):
                    mid = low + (high - low) // 2
                    if(matrix[i][mid] == target):
                        return True
                    elif (matrix[i][mid] > target):
                        high = mid - 1
                    else:
                        low = mid + 1
        return False