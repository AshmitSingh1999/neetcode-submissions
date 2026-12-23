#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minEatingSpeed(vector<int>& piles, int h) {
        int l =1 ;
        int r =*max_element(piles.begin(),piles.end());
        int n= piles.size();
        while(l<r)
        {
            int rate = l +(r-l)/2;
            int count =0;
            for(int i=0;i<n;i++)
            {
                count += (piles[i]+rate-1)/rate;
            }
            if(count <= h)
                r=rate;
            else 
            l = rate+1;
        }
        return r;
    }

};
