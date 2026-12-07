class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        ans = []
        maxHeap = []
        for x, y in points: 
            distance = (x - 0)**2 + (y - 0) **2
            heapq.heappush_max(maxHeap, (distance, x, y))
            if len(maxHeap) > k:
                heapq.heappop_max(maxHeap)
        return [[x, y] for dist, x, y in maxHeap]

        