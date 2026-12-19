class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = defaultdict(list)
        for u, v, w in edges:
            adj[u].append([v, w])
        
        shortest = {}
        minHeap = [[0, src]]

        while minHeap:
            w1, n1 = heapq.heappop(minHeap);
            if n1 in shortest:
                continue
            shortest[n1] = w1
            for n2, w2 in adj[n1]:
                heapq.heappush(minHeap, [w2 + w1, n2])

        for i in range(n):
            if i in shortest:
                continue
            shortest[i] = -1

        return shortest
            

        