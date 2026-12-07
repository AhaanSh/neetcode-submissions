class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = stones
        heapq.heapify_max(maxHeap)

        while len(maxHeap) > 1:
            stoneA = heapq.heappop_max(maxHeap)
            stoneB = heapq.heappop_max(maxHeap)

            if stoneA != stoneB:
                heapq.heappush_max(maxHeap, stoneA - stoneB)
        
        return maxHeap[0] if len(maxHeap) > 0 else 0
            
                




        