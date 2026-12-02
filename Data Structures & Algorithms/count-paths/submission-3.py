class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        bottomRow = [1 for _ in range(n)]



        for _ in range(m-1):
            currRow = [1 for _ in range(n)]
            for c in range(n-2, -1, -1):
                if c+1 >= n:
                    currRow[c] = bottomRow[c] + 0
                else:
                    currRow[c] = bottomRow[c] + currRow[c+1]
            bottomRow = currRow
            
        
        return bottomRow[0]
            
        

        