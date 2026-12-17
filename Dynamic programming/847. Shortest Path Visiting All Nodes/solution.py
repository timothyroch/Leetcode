class Solution:
    def shortestPathLength(self, graph: list[list[int]]) -> int:
        n = len(graph)
        complete_mask = (1<<n)-1
        q = deque((i, 1<<i) for i in range(n))
        seen = set(q)
        path_len = 0
        while q:
            for _ in range(len(q)):
                node, mask = q.popleft()
                if mask==complete_mask:
                    return path_len
                for nei in graph[node]:
                    new_mask = mask | (1<<nei)
                    if (nei, new_mask) not in seen:
                        seen.add((nei, new_mask))
                        q.append((nei, new_mask))
            path_len+=1

        return -1
