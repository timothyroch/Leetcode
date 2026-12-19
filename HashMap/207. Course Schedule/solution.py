class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        remaining, after = {i:0 for i in range(numCourses)}, {i:[] for i in range(numCourses)}
        for c, pr in prerequisites:
            remaining[c]+=1
            after[pr].append(c)

        queue = deque()
        taken = 0
        for c in range(numCourses):
            if remaining[c]==0:
                queue.append(c)
        
        while queue:
            curr = queue.popleft()
            taken+=1
            for c in after[curr]:
                remaining[c]-=1
                if remaining[c]<=0:
                    queue.append(c)
        return taken==numCourses
