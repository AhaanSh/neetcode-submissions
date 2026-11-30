class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        stack<int> waiting; 
        vector<int> ans(temperatures.size(), 0);
        for (int i = 0; i < temperatures.size(); i++) {
            while (!waiting.empty() && temperatures[i] > temperatures[waiting.top()]) {
                int j = waiting.top(); waiting.pop(); 
                ans[j] = i - j; 
            } 
            waiting.push(i); 
        }

        return ans; 
    }
};
