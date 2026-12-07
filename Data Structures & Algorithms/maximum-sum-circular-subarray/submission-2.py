class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        maxSum = float('-inf')
        currSum = float('-inf')


        for i in range(len(nums)):
            p = i
            currSum = nums[i]
            maxSum = max(maxSum, currSum)
            for j in range(len(nums) - 1):
                currSum = currSum + nums[(p + 1) % len(nums)]
                maxSum = max(maxSum, currSum)
                p = p + 1
        
        return maxSum
    


2



        