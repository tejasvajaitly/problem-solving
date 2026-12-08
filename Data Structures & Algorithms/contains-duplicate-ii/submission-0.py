class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        for L in range(len(nums)):
            for R in range(L+1, L+k+1):
                if R == len(nums):
                    return False
                if nums[L] == nums[R]:
                    return True
        
        return False
        
        

        