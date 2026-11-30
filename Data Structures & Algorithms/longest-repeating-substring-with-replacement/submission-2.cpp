class Solution {
public:
    int characterReplacement(string s, int k) {
        int longest = 0; 
        int l = 0; 
        int maxFreq = 0; 
        vector<int> freq(26, 0);

        for (int r = 0; r < s.size(); r++) {
            maxFreq = max(maxFreq, ++freq[s[r] - 'A']); 
            if (r - l + 1 - maxFreq > k) {
                freq[s[l] - 'A']--; 
                l++; 
            }
            longest = max(longest, r - l + 1); 
        }

        return longest; 
    }
};
