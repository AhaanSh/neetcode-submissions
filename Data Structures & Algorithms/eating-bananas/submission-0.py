class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lowerBoundK = 1
        upperBoundK = max(piles)
        ans = 0

        while lowerBoundK <= upperBoundK: 
            middle = lowerBoundK + ((upperBoundK - lowerBoundK) // 2)
            time = 0 
            for p in piles:
                time += math.ceil(float(p) / middle)
            if time <= h:
                ans = middle 
                upperBoundK = middle - 1
            else: 
                lowerBoundK = middle + 1
        
        return ans
                