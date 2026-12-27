class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # invariant: max-heap maintains the heavy stone on top, obliterate until single stone or not stone left
        # states: stones, x, y
        # termination: len(stones) < 2, then return stone, or 0
        # violation: if x != y then diff of x & y
        # time: O(n) + O(n log k), space: O(n)

        import heapq
        heap = []

        for stone in stones:
            heapq.heappush(heap, -stone)

        print(heap)

        # 6,4,3,2,2
        # 3,2 - 1, 2,,2

        while len(heap) >= 2:
            x = -heapq.heappop(heap)
            y = -heapq.heappop(heap)
            if x != y:
                diff = y-x
                heapq.heappush(heap, diff)
        
        return -heap[0] if heap else 0
        