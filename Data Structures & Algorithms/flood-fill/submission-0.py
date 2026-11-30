class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        Row = len(image)
        Col = len(image[0])
        myset = set()
        ogColor = image[sr][sc]

        def dfs(r, c):
            if r < 0 or r == Row:
                return
            if c < 0 or c == Col:
                return
            
            if (r, c) in myset:
                return
            
            if image[r][c] != ogColor:
                return
            

            image[r][c] = color
            myset.add((r, c))
            dfs(r+1, c)
            dfs(r, c+1)
            dfs(r-1, c)
            dfs(r, c-1)

        dfs(sr, sc)

        return image
