class Solution:
    def minDays(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        dirs=[[0,1],[1,0],[0,-1],[-1,0]]
        tin=[[-1]*m for _ in range(n)]
        low=[[-1]*m for _ in range(n)]
        timer=0
        islands=0
        land=0
        found=False
        def dfs(x,y,parent):
            nonlocal timer,found
            tin[x][y]=timer
            low[x][y]=timer
            timer+=1
            children=0
            for dx,dy in dirs:
                X=x+dx
                Y=y+dy
                if X<0 or Y<0 or X>=n or Y>=m:
                    continue
                if grid[X][Y]==0:
                    continue
                if (X,Y)==parent:
                    continue
                if tin[X][Y]==-1:
                    children+=1
                    dfs(X,Y,(x,y))
                    low[x][y]=min(low[x][y],low[X][Y])
                    if parent is not None and low[X][Y]>=tin[x][y]:
                        found=True
                else:
                    low[x][y]=min(low[x][y],tin[X][Y])
            if parent is None and children>=2:
                found=True
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    land+=1
                    if tin[i][j]==-1:
                        islands+=1
                        dfs(i,j,None)
        if islands!=1:
            return 0
        if land==1 or found:
            return 1
        return 2