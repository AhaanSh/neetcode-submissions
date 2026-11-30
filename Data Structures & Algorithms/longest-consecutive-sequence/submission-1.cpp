class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        unordered_set<int> seen; 
        for (int num : nums) seen.insert(num); 

        int longest = 0; 
        for (int num : seen) {
            if (seen.find(num - 1) == seen.end()) {
                int curr = 1; 
                while (seen.find(++num) != seen.end()) curr++; 
                longest = max(longest, curr);
            }
        }

        return longest;
    }
};
