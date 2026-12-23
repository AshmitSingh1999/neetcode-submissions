class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
         i ,j = len(text1),len(text2)

         dp = [[-1 for _ in range(j+1)] for _ in range(i+1)]

         def _longestCommonSubsequence(n,m):
            if n==0 or m==0 :
                return 0
            if dp[n][m] != -1:
                return dp[n][m]
            if text1[n-1] == text2[m-1]:
                dp[n][m]= 1 + _longestCommonSubsequence(n-1,m-1)

            else :
                dp[n][m]= max(_longestCommonSubsequence(n-1,m),_longestCommonSubsequence(n,m-1))
            return dp[n][m]

         return _longestCommonSubsequence(i,j)