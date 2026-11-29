class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map<string, vector<string>> freq; 
        for (string s : strs) {
            string key(26, 0); 
            for (char c : s) {
                key[c - 'a']++; 
            }
            freq[key].push_back(s); 
        }

        vector<vector<string>> ans; 
        for (auto& [frequency, words] : freq) {
            ans.push_back(words); 
        }

        return ans; 
    }
};
