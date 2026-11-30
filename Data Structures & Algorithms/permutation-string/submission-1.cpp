class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        vector<int> freqS1(26, 0); 
        for (char c : s1) freqS1[c - 'a']++; 

        int l = 0; 
        vector<int> freqS2(26, 0); 
        for (int r = 0; r < s2.size(); r++) {
            freqS2[s2[r] - 'a']++; 
            if (r - l + 1 != s1.size()) continue; 
            if (freqS1 == freqS2) return true; 
            else {
                freqS2[s2[l] - 'a']--; 
                l++; 
            }
        }

        return false; 
    }
};
