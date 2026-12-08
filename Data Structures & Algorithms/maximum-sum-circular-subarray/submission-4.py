class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globalMax = float('-inf')
        currMax = float('-inf')
        globalMin = float('+inf')
        currMin = float('+inf')
        total = 0

        for n in nums:
            currMax = max(n, currMax + n)
            globalMax = max(globalMax, currMax)

            currMin = min(n, currMin + n)
            globalMin = min(globalMin, currMin)

            total = total + n

        if globalMax < 0:
            return globalMax
        else:
            return max(globalMax, total - globalMin)



    






        