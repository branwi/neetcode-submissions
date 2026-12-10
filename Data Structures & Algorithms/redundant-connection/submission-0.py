class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parents = {}
        rank = {}
        n = len(edges)
        
        for i in range(1, n + 1):
            parents[i] = i
            rank[i] = 0

        for edge in edges:
            n1 = edge[0]
            n2 = edge[1]
            while parents[n1] != n1:
                n1 = parents[n1]
            while parents[n2] != n2:
                n2 = parents[n2]
            
            if n1 == n2:
                return [edge[0], edge[1]]
            else:     
                if rank[n1] == rank[n2]:
                    parents[n2] = n1
                    rank[n1] += 1
                elif rank[n1] > rank[n2]:
                    parents[n2] = n1
                elif rank[n2] > rank[n1]:
                    parents[n1] = n2

            