class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        time = 0
        fresh = 0
        q = deque()
        rows = len(grid)
        cols = len(grid[0])

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    fresh = fresh + 1
                if grid[i][j] == 2:
                    q.append([i, j])
        
        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()
                for d in directions:
                    newR = r + d[0]
                    newC = c + d[1]

                    if newR < 0 or newC < 0:
                        continue
                    if newR == rows or newC == cols:
                        continue
                    if grid[newR][newC] != 1:
                        continue

                 
                    fresh = fresh - 1
                    grid[newR][newC] = 2
                    q.append([newR, newC])
                    
            time = time + 1
        
        return time if fresh == 0 else -1

        