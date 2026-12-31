# Invariant:
#   rule 1 - smallest numbers stored smaller or equal to large number heap
#   rule 2 - size, the diff between two heaps is atmost 1
# state: min-heap for smallest, max-heap for largest
# termination: diff of two heap is more than 1, then move the element to the other heap

import heapq

class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []
        

    def addNum(self, num: int) -> None:
        # balance the heap here
        # max heap maintains the largest seen so far [2,3,4 <-] = 4
        # min heap maintains the smallest seen so far [-> 5,6,7] = 5

        if self.minheap and num > self.minheap[0]:
            heapq.heappush(self.minheap, num)
        else:
            heapq.heappush(self.maxheap, -num)

        x,y = len(self.maxheap), len(self.minheap)
        
        diff = abs(x-y)
        if diff > 1:
            if x > y:
                last = -heapq.heappop(self.maxheap)
                heapq.heappush(self.minheap, last)
            else:
                first = heapq.heappop(self.minheap)
                heapq.heappush(self.maxheap, -first)

    def findMedian(self) -> float:
        # if len of two heaps are same then get top elements and do average
        # if one is greater then take the top of it
        x,y = len(self.maxheap), len(self.minheap)
        if x > y:
            return -self.maxheap[0]
        elif x < y:
            return self.minheap[0]

        last = -self.maxheap[0]
        first = self.minheap[0]
        return (last + first)/2    
        
        