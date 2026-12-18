class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # each element of matrix of elem is a list
        start, end = 0, len(matrix) * len(matrix[0]) - 1
        while start <= end:
            mid = (start + end) // 2
            row = mid // len(matrix[0])
            column = mid % len(matrix[0])
            val = matrix[row][column]
            if val == target:
                return True
            elif val < target:
                start = mid + 1
            else:
                end = mid - 1
        return False
