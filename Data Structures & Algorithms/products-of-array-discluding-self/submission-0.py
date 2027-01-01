class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        suffix = [1] * len(nums)
        output = [1] * len(nums)
        mul = 1
        for n in nums:
            mul = mul * n
            prefix.append(mul)
        
        mul = 1
        for n in range(len(nums) - 1, -1, -1):
            mul = mul * nums[n]
            suffix[n] = mul
        
        for i in range(len(nums)):
            l = prefix[i - 1] if i > 0 else 1
            r = suffix[i+1] if i < len(nums) - 1 else 1

            output[i] = l * r
        
        return output



        