class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        if n<3:
            return []
        res = []

        # Brute Force
        # for i in range(n-2):
        #     for j in range(i+1, n-1):
        #         for k in range(j+1, n):
        #             tsum = nums[i]+nums[j]+nums[k]
        #             if tsum==0:

        #                 triplet = sorted([nums[i],nums[j], nums[k]])
        #                 if triplet not in res:
        #                     res.append(triplet)
        # return res

        nums.sort()
        for i in range(n-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            l, r = i+1, n-1
            while l<r:
                tsum = nums[i]+nums[l]+nums[r]
                if tsum<0:
                    l+=1
                elif tsum>0:
                    r-=1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1
                    while l+1<n and nums[l]==nums[l-1]:
                        l+=1
                    while r-1>0 and nums[r+1]==nums[r]:
                        r-=1

        return res
