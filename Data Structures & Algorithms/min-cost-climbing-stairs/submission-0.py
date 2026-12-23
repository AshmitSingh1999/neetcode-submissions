class Solution:
    def __init__(self):
        self.dp={}
    
    def minCostClimbingStairsHelper(self,cost,n)->int:
        if n <= 1:
            return 0
        if n in self.dp:
            return self.dp[n]
        self.dp[n] = min(cost[n-1]+self.minCostClimbingStairsHelper(cost,n-1),cost[n-2]+self.minCostClimbingStairsHelper(cost,n-2))
        return self.dp[n]

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        return self.minCostClimbingStairsHelper(cost,len(cost))
        