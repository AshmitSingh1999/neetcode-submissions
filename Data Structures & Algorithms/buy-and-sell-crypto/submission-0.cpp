class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n= prices.size();
        vector<int> v(n+1,0);
        
        for(int i=n-1;i>=0;i--)
        {
            v[i]=max(prices[i],v[i+1]);
        }
        int ans=0;
        for(int i=0;i<n;i++)
        {
            ans =max(ans, v[i+1]-prices[i]);
        }
        return ans;
    }
};
