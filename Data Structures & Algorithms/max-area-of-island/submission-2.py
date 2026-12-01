class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visit = set()
        row = len(grid)
        col = len(grid[0])
        res = 0

        def dfs(r, c):
            if r < 0 or c < 0:
                return 0
            if r == row or c == col:
                return 0
            if grid[r][c] == 0:
                return 0
            if (r, c) in visit:
                return 0
            
            visit.add((r, c))
            up = dfs(r, c+1)
            down = dfs(r+1, c)
            left = dfs(r, c-1)
            right = dfs(r-1, c)

            return up + down + left + right + 1
        
        for i in range(row):
            for j in range(col):
                if (i, j) not in visit and grid[i][j] == 1:
                    res = max(dfs(i, j), res)
        
        return res


        