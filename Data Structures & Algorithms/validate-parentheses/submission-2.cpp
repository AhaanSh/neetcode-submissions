class Solution {
public:
    bool isValid(string s) {
        unordered_map<char, char> dict = {{'(', ')'}, {'[', ']'}, {'{', '}'}}; 
        stack<char> open; 
        for (char c : s) {
            if (c == '(' || c == '{' || c == '[') open.push(c);
            else {
                if (open.empty() || c != dict[open.top()]) return false; 
                else open.pop(); 
            }
        }

        return open.empty(); 
    }
};
