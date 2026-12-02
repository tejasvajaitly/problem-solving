class Solution:
    def rob(self, nums: List[int]) -> int:
        h1 = nums[-1]
        

        if len(nums) == 1:
            return h1
        h2 = max(nums[-1], nums[-2])
        
        if len(nums) == 2:
            return h2
        


        for i in range(len(nums)-3, -1, -1):
            tmp = max(h1+nums[i], h2)

            h1 = h2
            h2 = tmp
        
        return h2


        