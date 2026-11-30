class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int longest = 0; 
        int l = 0; 
        unordered_set<char> window;
        for (int r = 0; r < s.size(); r++) {
            while (l < r && window.find(s[r]) != window.end()) {
                window.erase(s[l]);
                l++; 
            }
            window.insert(s[r]);  
            int len = r - l + 1; 
            longest = max(len, longest); 
        }

        return longest;
    }
};
