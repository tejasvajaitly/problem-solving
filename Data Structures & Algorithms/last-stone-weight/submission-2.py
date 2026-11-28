class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones.sort()
        while stones:
            if len(stones) == 1:
                return stones[0]
            
            y = stones.pop()
            x = stones.pop()
            if x == y:
                continue
            if x < y:
                stones.append(y - x)
                stones.sort()
            
        return 0
        