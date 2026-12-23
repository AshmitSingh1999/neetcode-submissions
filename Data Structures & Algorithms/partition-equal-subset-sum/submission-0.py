class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        W = sum(nums)
        print(W)
        if W%2 != 0 :
            return False
        W=int(W/2)
        print(W)

        n = len(nums)
        dp = [[False for _ in range(W+1)] for _ in range(n+1)]
        for i,row in enumerate(dp):
            for j,item in enumerate(row):
                if i == 0: 
                    dp[i][j]=False
                elif j == 0:
                    dp[i][j]=True
                elif nums[i-1] <= j:
                    dp[i][j]= dp[i-1][j-nums[i-1]] or dp[i-1][j]
                else :
                    dp[i][j] = dp[i-1][j]
            

        print (dp)
        return dp[n][W]
        