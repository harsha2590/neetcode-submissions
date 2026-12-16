class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions=[[1,0],[-1,0],[0,1],[0,-1]]
        rows=len(grid)
        cols=len(grid[0])
        def dfs(r,c):
            if r<0 or c<0 or r>=rows or c>=cols or grid[r][c]==0:
                return 0
            grid[r][c]=0
            area=1
            for i,j in directions:
                area+=dfs(r+i,c+j)
            return area    
        area=0
        for r in range(rows):
            for c in range(cols):
                area=max(dfs(r,c),area)
        return area                
        