class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        while len(nums1)>m:
            nums1.pop()
        nums1.extend(nums2)
        for i in range(len(nums1)):
            if i<len(nums1)-1:
                if nums1[i]>nums1[i+1]:
                    x,y=i,i+1
                    nums1[x],nums1[y]=nums1[y],nums1[x]
