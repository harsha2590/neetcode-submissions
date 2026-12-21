class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows=len(grid)
        cols=len(grid[0])
        visit=set()
        q=deque()
        directions=[[-1,0],[1,0],[0,1],[0,-1]]
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]==0:
                    visit.add((i,j))
                    q.append([i,j])
        dist=0
        while q:
            for i in range(len(q)):
                r,c=q.popleft()
                grid[r][c]=dist
                for dr,dc in directions:
                    nr=dr+r
                    nc=dc+c
                    if nr<0 or nc<0 or (nr,nc) in visit or nr>=rows or nc>=cols or grid[nr][nc]==-1:
                        continue
                    visit.add((nr,nc))
                    q.append([nr,nc])
            dist+=1                