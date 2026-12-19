class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:

        # First attempt
        # n = len(edges)
        # edges = edges[::-1]
        # graph = {i:[] for i in range(1, n+1)}
        # for u, v in edges:
        #     graph[u].append(v)
        #     graph[v].append(u)

        # for i in range(n):
        #     queue = deque()
        #     u, v = edges[i]
        #     graph[u].remove(v)
        #     graph[v].remove(u)
        #     seen = set()
        #     if i==0:
        #         start = edges[1][0]
        #     else:
        #         start = edges[0][0]
        #     seen.add(start)
        #     for nei in graph[start]:
        #         queue.append(nei)
        #         seen.add(nei)
        #     while queue:
        #         curr = queue.popleft()
        #         for nei in graph[curr]:
        #             if nei not in seen:
        #                 queue.append(nei)
        #                 seen.add(nei)

        #     if len(seen)==n:
        #         return [u, v]
        #     graph[u].append(v)
        #     graph[v].append(u)
                
    
        n = len(edges)
        parent = list(range(n+1))

        def find(x):
            while parent[x]!=x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in edges:
            nu, nv = find(u), find(v)
            if nu == nv:
                return [u, v]
            parent[nv] = nu

        
