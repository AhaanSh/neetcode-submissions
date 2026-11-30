class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        vector<vector<int>> ans; 
        ranges::sort(nums); 
        for (int i = 0; i < nums.size(); i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue; 
            int remaining = 0 - nums[i]; 
            int l = i + 1, r = nums.size() - 1; 
            while (l < r) {
                int sum = nums[l] + nums[r];
                if (sum == remaining) {
                    ans.push_back({nums[l], nums[r], nums[i]});
                    l++;
                    r--; 
                    while (l < r && nums[l] == nums[l - 1]) l++; 
                }
                else if (sum < remaining) l++; 
                else r--; 
            }
        }

        return ans; 
    }
};
