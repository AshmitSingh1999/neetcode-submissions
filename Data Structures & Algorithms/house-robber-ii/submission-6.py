class Solution:

    def robHelper(self , nums : List[int]) -> int:
        self.dp = {}
        return self._rob(nums,len(nums))
       
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n==0 :
            return 0
        if n==1:
            return nums[0]
        
        return max(self.robHelper(nums[1:] ),self.robHelper(nums[:-1]))

    def _rob(self,nums ,n):
        if n <=0 :
            return 0
        if n==1:
            return nums[0]
        if n in self.dp:
            return self.dp[n]
        self.dp[n]=max(nums[n-1]+self._rob(nums,n-2),self._rob(nums,n-1))
        return self.dp[n]   
