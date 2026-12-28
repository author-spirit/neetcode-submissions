class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Invariant: min-heap maintains the k elements seen so far, least frequent sits on top
        # state: heap, freq
        # termination: if len(heap) > k, pop least frequent
        # time: O(n) + O(m log k), space: O(m)

        import heapq

        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        heap = []

        for num in freq:
            heapq.heappush(heap, (freq[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
            
        return [num for _, num in heap]
