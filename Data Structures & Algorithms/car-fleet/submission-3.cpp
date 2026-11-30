class Solution {
public:
    int carFleet(int target, vector<int>& position, vector<int>& speed) {
        vector<pair<int, int>> cars; 
        for (int i = 0; i < position.size(); i++) {
            cars.push_back({position[i], speed[i]}); 
        }

        sort(cars.begin(), cars.end(), greater<>()); 
        stack<double> s; 
        for (auto& [pos, speed] : cars) {
            double time = (double)(target - pos) / speed; 
            if (!s.empty()) {
                double fleetTimeToArrival = s.top(); 
                if (fleetTimeToArrival < time) s.push(time); 

            } else s.push(time); 
        }

        return s.size(); 
    }
};