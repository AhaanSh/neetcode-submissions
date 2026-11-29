class Solution {
public:

    string encode(vector<string>& strs) {
        string res; 
        for (string s : strs) {
            int length = s.size(); 
            res += to_string(length) + "#" + s; 
        }

        return res; 
    }

    vector<string> decode(string s) {
        vector<string> ans;
        int i = 0; 
        while (i < s.size()) {
            int j = i; 
            while (s[j] != '#') j++; 
            int length = stoi(s.substr(i, j - i));
            ans.push_back(s.substr(j + 1, length));
            i = j + length + 1; 
        }

        return ans; 
    }
};
