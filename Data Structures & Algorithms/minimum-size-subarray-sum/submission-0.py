class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        res = float('inf')
        currSum = 0
        L = 0

        for R in range(len(nums)):
            currSum = currSum + nums[R]
            if currSum >= target:
                res = min(res, R - L + 1)

                while L < R:
                    currSum = currSum - nums[L]
                    L = L + 1
                    if currSum >= target:
                        res = min(res, R - L + 1)
                    else:
                        break;
        
        return 0 if res == float('inf') else res


            
