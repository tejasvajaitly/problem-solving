class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1
        L = 0
        prevPattern = None

        for R in range(1, len(arr)):
            if arr[R-1] < arr[R]:
                if not prevPattern:
                    prevPattern = "up"
                    res = max(res, R - L + 1)
                elif prevPattern == "up":
                    L = R - 1
             
                elif prevPattern == "down":
                    prevPattern = "up"
                    res = max(res, R - L + 1)
            elif arr[R-1] > arr[R]:
                if not prevPattern:
                    prevPattern = "down"
                    res = max(res, R - L + 1)
                elif prevPattern == "down":
                    L = R - 1
        
                elif prevPattern == "up":
                    prevPattern = "down"
                    res = max(res, R - L + 1)
            else:
                L = R
                res = max(res, R - L + 1)
                prevPattern = None
        
        return res