class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # invariant: max heap maintains the ready tasks, top has highest tasks
        # state: heap, templist, result
        # termination: if heap and templist are empty
        # time: O(n), O(m log k)
        # pattern: max-heap, greedy

        import heapq

        counts = {}
        for task in tasks:
            counts[task] = counts.get(task, 0) + 1

        heap = [(-counts[t], t) for t in counts]
        heapq.heapify(heap)

        time = 0

        while heap:
            templist = []
            for i in range(n+1):

                if not templist and not heap:
                    break

                time +=1
                if heap:
                    count, _task = heapq.heappop(heap)
                    count = abs(count)
                    if count - 1 > 0:
                        templist.append((-(count-1), _task))

            for data in templist:
                heapq.heappush(heap, data)
        
        return time




                