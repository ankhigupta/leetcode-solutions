class Solution(object):
    def thirdMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        first=second=third=float('-inf')

        for x in nums:
            if x in (first,second,third):
                continue

            if first<x:
                third=second
                second=first
                first=x

            elif second<x:
                third=second
                second=x

            elif third<x:
                third=x

        if third==float('-inf'):
            return first
        else:
            return third