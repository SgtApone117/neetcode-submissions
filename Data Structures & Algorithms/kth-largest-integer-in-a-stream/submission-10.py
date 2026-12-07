import heapq as hq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            hq.heappush(self.heap, val)
        elif val > self.heap[0]:
            hq.heappushpop(self.heap, val)
        return self.heap[0]

