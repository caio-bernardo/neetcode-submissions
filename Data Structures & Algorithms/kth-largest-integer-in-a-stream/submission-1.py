import heapq
class KthLargest:

    # O(nlogK)
    def __init__(self, k: int, nums: List[int]):
        # Makes a maxheap of k elements
        self.k = k
        self.heap = nums
        heapq.heapify(self.heap)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

    # O(log k)
    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
