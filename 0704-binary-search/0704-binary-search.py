class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        start=0
        end=len(nums)-1
        found=False
        while start<=end:
            mid=(start+end)//2
            if nums[mid]==target:
                return mid
                found=True
                break
            elif nums[mid]>target:
                end=mid-1
            else:
                start=mid+1
        if not found:
            return -1