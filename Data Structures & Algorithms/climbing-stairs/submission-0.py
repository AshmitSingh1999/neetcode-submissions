class Solution:
    def __init__(self):
        self.dp = {}
    
    def climbStairsHelper(self, n: int) -> int:
        if n == 0 or n == 1:
            return 1
        if n in self.dp:
            return self.dp[n]
        self.dp[n] = self.climbStairsHelper(n-1) + self.climbStairsHelper(n-2)
        return self.dp[n]
        
    def climbStairs(self, n: int) -> int:
        return self.climbStairsHelper(n)
