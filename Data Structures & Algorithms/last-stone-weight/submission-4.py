import heapq as hq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-stone for stone in stones]
        
        hq.heapify(heap)
        # print(heap)
        while len(heap) > 1:
            y = -heap[0]
            hq.heappop(heap)
            x = -heap[0]
            hq.heappop(heap)
            if y > x:
                hq.heappush(heap,-(y-x))
            # print(heap)
        return 0 if not heap else -heap[0]

        