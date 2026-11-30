class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        l, r = 0, (cols * rows - 1)
        while l <= r:
            mid = l + (r - l) // 2
            row = mid // cols
            col = mid % cols
            cell = matrix[row][col]
            if cell == target:
                return True
            elif cell > target:
                r = mid - 1
            else:
                l = mid + 1
        return False