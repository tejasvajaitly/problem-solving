class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        leftMax = height[l]
        rightMax = height[r]
        res = 0

        while l < r:
            if leftMax < rightMax:
                l = l + 1
                res = res + max(0, leftMax - height[l])
                leftMax = max(leftMax, height[l])
            else:
                r = r - 1
                res = res + max(0, rightMax - height[r])
                rightMax = max(rightMax, height[r])
        
        return res
        
        