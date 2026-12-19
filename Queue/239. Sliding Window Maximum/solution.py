class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        res = []
        nsteps = len(nums)-k+1
        indices = deque()
        for i in range(k):
            last = nums[i]
            while indices and nums[indices[-1]]<=last:
                indices.pop()
            indices.append(i)
        
        res.append(nums[indices[0]])
        
        for i in range(1, nsteps):
    
            while indices and indices[0]<i:
                indices.popleft()

            nelem = nums[i+k-1]
            while indices and nums[indices[-1]]<=nelem:
                indices.pop()
            indices.append(i+k-1)

            res.append(nums[indices[0]])

        return res
