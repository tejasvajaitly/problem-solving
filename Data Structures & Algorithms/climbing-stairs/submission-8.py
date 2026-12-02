class Solution:
    def climbStairs(self, n: int) -> int:


        n1 = 1
        n2 = 2

        if n == 1:
            return n1
        if n == 2:
            return n2

        counter = 3

        while counter <= n:
            tmp = n2

            n2 = n2 + n1
            n1 = tmp
            counter = counter + 1
        return n2
