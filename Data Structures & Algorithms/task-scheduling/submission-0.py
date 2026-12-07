class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        '''
        when we do a specific task, we cannot do that task again until time + n so use a queue to store (count, next available time)
        take the most frequent task, if there are remaining values to schedule add it to the queue
        if the top of the queue next available time == time, push the count to the heap and pop from the q 
        heap stores tasks ready to be scheduled, the queue holds tasks that are waiting
        '''

        q = deque()
        maxHeap = list(Counter(tasks).values())
        heapq.heapify_max(maxHeap)
        time = 0

        while maxHeap or q: 
            time += 1
            if maxHeap: 
                count = heapq.heappop_max(maxHeap) - 1
                if count: 
                    q.append((count, time + n))
            if q and q[0][1] == time:
                heapq.heappush_max(maxHeap, q.popleft()[0])
        return time

                
            
        