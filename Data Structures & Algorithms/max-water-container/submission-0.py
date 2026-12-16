class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L = 0
        R = len(heights) - 1
        res = 0
        while L < R:
            LHeight = heights[L]
            RHeight = heights[R]
            area = (R - L) * min(LHeight, RHeight)
            res = max(res, area)

            if LHeight > RHeight:
                R = R - 1
            else:
                L = L + 1
        
        return res

        