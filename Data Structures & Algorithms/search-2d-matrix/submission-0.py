class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        coln = len(matrix[0])
        for r in range(rows):
            for c in range(coln):
                if matrix[r][c] == target:
                    return True
        return False

        