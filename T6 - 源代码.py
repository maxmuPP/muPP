class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        numlist={}
        repeat=-1
        n=len(nums)
        for num in nums:
            if num in numlist:
                repeat=num
            numlist[num]=numlist.get(num, 0)+1
        miss=-1
        for i in range(1,n+1):
            if i not in numlist:
                miss=i
                break
        return [repeat,miss]
