class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        L = 0

        while L + 1 < len(nums):
            if nums[L] == nums[L+1]:
                nums[L] = None
            L = L + 1

        L = 0
    
        while L + 1 < len(nums):
            if nums[L] == None:
                R = L + 1
                while R + 1 < len(nums) and nums[R] == None:
                    R = R + 1
                
                nums[L] = nums[R]
                nums[R] = None

            L = L + 1


        L = 0

        while L < len(nums):
            if nums[L] != None:
                L = L + 1
            else:
                break
        
        finalNums = nums[0:L]
        
        return len(finalNums)






        