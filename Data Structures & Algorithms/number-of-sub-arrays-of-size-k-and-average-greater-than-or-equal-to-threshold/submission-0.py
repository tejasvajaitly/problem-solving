class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        res = 0
        L = 0
        currTotal = 0

        for R in range(len(arr)):
            currTotal = currTotal + arr[R]

            if (R - L + 1) == k:
                if currTotal/(R - L + 1) >= threshold:
                    res = res + 1
                
                currTotal = currTotal - arr[L]
                L = L + 1
        
        return res



        