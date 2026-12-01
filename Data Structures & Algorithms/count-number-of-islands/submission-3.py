class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        mySet = set()

        Row = len(grid)
        Col = len(grid[0])

        res = 0

        def dfs(r, c):
            if r < 0 or c < 0:
                return
            if r == Row or c == Col:
                return
            if grid[r][c] == "0":
                return
            if (r, c) in mySet:
                return
            
            mySet.add((r, c))

            dfs(r, c+1)
            dfs(r+1, c)
            dfs(r, c-1)
            dfs(r-1, c)


        for i in range(0, Row):
            for j in range(0, Col):
                if (i, j) not in mySet and grid[i][j] == "1":
                    dfs(i, j)
                    res = res + 1
        
        return res

        