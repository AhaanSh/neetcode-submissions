class Solution {
public:
    //solution w/out division 
    vector<int> productExceptSelfFollowUp(vector<int>& nums) {
        vector<int> totalBefore(nums.size(), 0); 
        vector<int> totalAfter(nums.size(), 0); 

        totalBefore[0] = 1; 
        for (int i = 1; i < nums.size(); i++) {
            totalBefore[i] = totalBefore[i - 1] * nums[i - 1]; 
        }

        totalAfter[nums.size() - 1] = 1; 
        for (int i = nums.size() - 2; i >= 0; i--) {
            totalAfter[i] = totalAfter[i + 1] * nums[i + 1]; 
        }

        vector<int> ans(nums.size(), 0); 
        for (int i = 0; i < nums.size(); i++) {
            ans[i] = totalBefore[i] * totalAfter[i]; 
        }

        return ans; 
    }

    vector<int> productExceptSelf(vector<int>& nums) {
        int numZero = 0; 
        int total = 1; 
        vector<int> ans(nums.size(), 0); 
        for (int num : nums) {
            if (num == 0) numZero++; 
            else total *= num; 
        }

        if (numZero > 1) return ans; 
        for (int i = 0; i < nums.size(); i++) {
            if (numZero == 1) {
                if (nums[i] == 0) ans[i] = total; 
            } else {
                ans[i] = total / nums[i]; 
            }
        }

        return ans; 
    }
};
