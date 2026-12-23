class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows=len(matrix)
        cols=len(matrix[0])
        l,r=0,rows*cols-1
        while l<=r:
            mid=l+(r-l)//2
            row=mid//cols
            c=mid%cols
            if target==matrix[row][c]:
                return True
            elif target>matrix[row][c]:
                l=mid+1
            else:
                r=mid-1
        return False
        