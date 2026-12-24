class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        coln = len(matrix[0])

        l ,r =0 , rows*coln -1

        while l<=r:
            mid = (l+r)//2
            i,j =mid//coln , mid % coln

            if matrix[i][j]<target:
                l= mid+1
            elif matrix[i][j]>target:
                r=mid-1
            else:
                return True
        return False 

        
        

        