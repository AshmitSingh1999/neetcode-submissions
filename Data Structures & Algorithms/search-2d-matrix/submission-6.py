class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        coln = len(matrix[0])

        top,bot = 0,rows-1

        while top<=bot: 
            mid = (top+bot)//2
            if matrix[mid][-1]<target:
                top = mid +1 
            elif matrix[mid][0]>target:
                bot = mid-1
            else:
                break
        
        if bot<top:
            return False
        row=(top+bot)//2
        l,r=0,coln-1

        while l<=r:
            mid = (l+r)//2
            if target == matrix[row][mid]:
                return True
            elif matrix[row][mid] < target:
                l=mid+1
            else:
                r=mid-1

        
        return False

        
        

        