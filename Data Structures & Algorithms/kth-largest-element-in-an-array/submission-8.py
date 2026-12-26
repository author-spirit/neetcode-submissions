class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Invariant: min heap maintains the k largest seen so far, keeps the smallest at top
        # states: heap, k
        # termination: if len(heap) > k, then pop the smallest to accomodate k elements
        # time: n + O(n log k); space: O(k)

        import heapq
        heap = []

        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)
            
        return heap[0]


        