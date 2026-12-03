class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])

        grid = [[0] * (cols + 1) for _ in range(rows+ 1)]

        grid[rows][cols-1] = 1


        for r in range(rows - 1, -1, -1):
            for c in range(cols -1, -1, -1):
                if obstacleGrid[r][c] == 1:
                    grid[r][c] = 0
                else:
                    grid[r][c] = grid[r][c+1] + grid[r+1][c]
        
        return grid[0][0]

                 


        