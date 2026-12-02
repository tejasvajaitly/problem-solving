class Solution:
    def rob(self, nums: List[int]) -> int:
        cache = {}

        def dfs(house):
            if house >= len(nums):
                return 0
            if house in cache:
                return cache[house]
            a = dfs(house+2) + nums[house]
            b = dfs(house+1)
            cache[house] = max(a, b)
            return max(a, b)
        
        return dfs(0)
        