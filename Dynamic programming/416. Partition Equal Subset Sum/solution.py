class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total%2==1:
            return False
        subSum = total//2

        sums = [False]*(subSum+1)
        sums[0] = True

        for i in range(len(nums)):
            n = nums[i]
            for j in range(subSum, n-1, -1):
                if sums[j-n]:
                    sums[j] = True
                    

        return sums[-1]
