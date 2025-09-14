from typing import List
class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        n=len(nums)
        key=nums[0]+nums[1]+nums[2]
        for i in range(n):
            l,r=i+1,n-1
            while l<r:
                now=nums[i]+nums[l]+nums[r]
                if now==target:
                    return target
                if abs(now-target)<abs(key-target):
                    key=now
                if now<target:
                    l+=1
                else:
                    r-=1
        return key
