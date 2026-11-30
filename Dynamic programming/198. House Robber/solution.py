class Solution:
    def rob(self, nums: list[int]) -> int:
        maximums = [0]*(len(nums)+2)
        for i in range(len(nums)-1, -1, -1):
            maximums[i] = max(nums[i]+maximums[i+2], maximums[i+1])
        return maximums[0]
