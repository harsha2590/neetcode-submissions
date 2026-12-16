class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions=[[1,0],[-1,0],[0,1],[0,-1]]
        rows=len(grid)
        cols=len(grid[0])
        islands=0
        def dfs(r,c):
            if r<0 or c<0 or r>=rows or c>=cols or grid[r][c]=='0':
                return
            grid[r][c]='0'
            for i,j in directions:
                dfs(r+i,c+j)
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=='1':
                    dfs(i,j)
                    islands+=1
        return islands           
        