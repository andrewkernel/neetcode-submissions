import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-stone for stone in stones]
        heapq.heapify(heap)
        
        if len(heap) == 1:
            return -heap[0]

        while len(heap) > 1:
            x, y = -heapq.heappop(heap), -heapq.heappop(heap)
          
            if x > y:
                heapq.heappush(heap, y-x)
        
        if len(heap) == 0:
            return 0
        else:
            return -heap[0]
        
        
        