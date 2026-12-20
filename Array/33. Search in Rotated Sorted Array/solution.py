class Solution:
    def search(self, nums: list[int], target: int) -> int:
        if nums[0] == target:
            return 0
        elif nums[-1] == target:
            return len(nums)-1
        if len(nums)==1:
            return 0 if nums[0]==target else -1

        start = nums[0]
        end = nums[-1]
        n = len(nums)
        l, r = 0, n-1
        pivot = 0

        while l<=r:
            middle = (l+r)//2
            if middle > 0 and middle < n-1:
                if nums[middle+1]<nums[middle]:
                    pivot = middle
                    break
                elif nums[middle]<end:
                    r = middle-1
                else:
                    l = middle+1
            else:
                if middle == n-1:
                    if nums[middle-1]>nums[middle]:
                        pivot = n-1
                else:
                    if nums[1]>nums[0]:
                        pivot=1
                break

        if target == nums[pivot]:
            return pivot
        if target<nums[pivot] and target>nums[-1]:
            l, r = 0, pivot-1
        else:
            l, r = pivot+1, n-1

        while l<=r:
            middle = (l+r)//2 
            if nums[middle]==target:
                return middle
            elif nums[middle]>target:
                r=middle-1
            else:
                l = middle+1

        return -1      
