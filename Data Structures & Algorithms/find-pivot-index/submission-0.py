class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefixsum = []
        sum = 0
        for n in nums:
            sum = sum + n
            prefixsum.append(sum)
        
        p1, p2 = 0, len(prefixsum) -1

        while p1 <= p2:
            lsum = prefixsum[p1-1] if p1 - 1 >= 0 else 0
            rsum = prefixsum[p2] - prefixsum[p1] if p1 < p2 else 0

            if lsum == rsum:
                return p1
            p1=p1+1
        
        return -1
