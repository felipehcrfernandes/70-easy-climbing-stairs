import functools


class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1 or n == 0:
            return 1
        else:
            return self.climbStairs(n-2) + self.climbStairs(n-1)




s = Solution()

print(s.climbStairs(4))