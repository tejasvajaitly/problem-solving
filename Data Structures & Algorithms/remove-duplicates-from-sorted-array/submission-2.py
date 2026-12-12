class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        L = 1
        R = 1

        while R < len(nums):
            if nums[R] != nums[R-1]:
                nums[L] = nums[R]
                L = L + 1
            R = R + 1

        k = len(nums[0:L])
        return k
