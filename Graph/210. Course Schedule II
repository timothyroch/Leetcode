class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        remaining = [0]*numCourses
        after = {i:set() for i in range(numCourses)}
        for it in prerequisites:
            crs, prq = it[0], it[1]
            after[prq].add(crs)
            remaining[crs]+=1

        res = []
        queue = deque()
        for i in range(numCourses):
            if remaining[i] <= 0:
                queue.append(i)

        while len(queue) > 0:
            curr = queue.popleft()
            res.append(curr)
            for c in after[curr]:
                remaining[c]-=1
                if remaining[c]<=0:
                    queue.append(c)

        if len(res)!=numCourses:
            return []
        else:
            return res
