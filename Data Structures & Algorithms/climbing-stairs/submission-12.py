class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 0
        elif n == 1:
            return 1
        elif n == 2:
            return 2
        before = 1
        after = 2
        for _ in range (n-2):
            tmp = before + after
            before = after
            after = tmp
        return after