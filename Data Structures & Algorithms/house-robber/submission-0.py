class Solution:
    def __init__(self):
        self.dp={}

    def robHelper(self,nums : List[int], n : int) -> int:
        if n <= 0 :
            return 0
        if n in self.dp :
            return self.dp[n]
        self.dp[n] = max(nums[n-1]+ self.robHelper(nums , n-2), self.robHelper(nums,n-1))
        return self.dp[n]
    def rob(self, nums: List[int]) -> int:
        return self.robHelper(nums , len(nums))
        