class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        visit = set()
        q = deque()
        rows = len(grid)
        cols = len(grid[0])
        res = 0

        def bfs():
            nonlocal q
            nonlocal res
            while q:
                qLen = len(q)
                res = res + 1
                for _ in range(qLen):
                    point = q.popleft()
                    r = point[0]
                    c = point[1]
                    if r == rows - 1 and c == cols - 1:
                        return res

                    direction = [[0, 1], [0, -1], [1, 0], [-1, 0], [1, 1], [-1, -1], [-1, 1], [1, -1]] 

                    for d in direction:
                        if r + d[0] < 0 or c + d[1] < 0:
                            continue
                        if r + d[0] >= rows or c + d[1] >= cols:
                            continue
                        if (r+ d[0], c + d[1]) in visit:
                            continue
                        if grid[r+d[0]][c+d[1]] == 1:
                            continue
                        
                        visit.add((r+d[0], c+d[1]))
                        q.append([r+d[0], c+d[1]])
            return -1
        q.append([0, 0])
        visit.add((0, 0))
        if grid[0][0] == 1:
            return -1
        return bfs()

                        
                    


        