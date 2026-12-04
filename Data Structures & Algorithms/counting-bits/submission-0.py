class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []
        for i in range(n+1):
            total = 0
            while i:
                total = total + i % 2
                i = i >> 1
            res.append(total)
        
        return res

        