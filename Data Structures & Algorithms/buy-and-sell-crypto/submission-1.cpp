class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int maxP = 0; 
        int l = 0; 
        for (int r = 1; r < prices.size(); r++) {
            int currP = prices[r] - prices[l]; 
            if (prices[r] < prices[l]) l = r; 
            maxP = max(currP, maxP); 
        }

        return maxP; 
    }
};
