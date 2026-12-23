class Solution {
public:
    int trap(vector<int>& height) {
        int n = height.size();
        vector<int> pre(n,0), post(n,0);
        int ml=-1;
        for(int i=0;i<n;i++)
        {
            ml=max(ml,height[i]);
            pre[i]=ml;
            }
        int mr=-1;

        for(int i=n-1;i>=0;i--){
            mr=max(mr,height[i]);
            post[i]=mr;
        }
       
    
        int ans=0;
        for(int i=0;i<n;i++)
        {
          
            
                ans+=min(pre[i],post[i])-height[i];
                cout<<i<<"/n";
            
        }
        return ans;
    }
};