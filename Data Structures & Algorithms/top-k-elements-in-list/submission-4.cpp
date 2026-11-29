class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> freq; 
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> minHeap; 
        
        for (int num : nums) freq[num]++; 

        for (auto& [num, count] : freq) {
            minHeap.push({count, num}); 
            if ((int)minHeap.size() > k) minHeap.pop(); 
        }

        vector<int> ans; 
        for (int i = 0; i < k; i++) {
            auto [frequency, number] = minHeap.top(); 
            minHeap.pop(); 
            ans.push_back(number); 
        }

        return ans; 
    }
};
