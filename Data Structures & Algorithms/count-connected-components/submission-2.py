class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parents = {}
        rank = {}
        for i in range(n):
            parents[i] = i
            rank[i] = 0
        
        def find(x):
            curr = x
            while parents[curr] != curr:
                curr = parents[curr]
            
            while parents[x] != curr:
                nxt = parents[x]
                parents[x] = curr
                x = nxt

            return curr
        
        def union(n1, n2):
            p1 = find(n1)
            p2 = find(n2)

            if p1 == p2: #these two components are already connected
                return
            if rank[p1] == rank[p2]:
                parents[p2] = p1
                rank[p1] += 1
            elif rank[p1] > rank[p2]:
                parents[p2] = p1
            else:
                parents[p1] = p2

        for edge in edges:
            union(edge[0], edge[1])

        seen = set()
        total = 0
        for i in range(n):
            if find(i) not in seen:
                seen.add(find(i))
                total += 1
        return total