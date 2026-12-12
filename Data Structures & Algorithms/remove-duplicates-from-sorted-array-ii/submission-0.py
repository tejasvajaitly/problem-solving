class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        L = 0
        R = 0

        while R < len(nums):
            counter = 1
            while R + 1 < len(nums) and nums[R] == nums[R + 1]:
                counter = counter + 1
                R = R + 1
            
            for i in range(min(counter, 2)):
                nums[L] = nums[R]
                L = L + 1
            R = R + 1
            
        return L

            


        