class Solution(object):
    def increasingTriplet(self, nums):
        first=max(nums)
        second=max(nums)
        third=max(nums)
        for i in nums:
            if first>=i:
                first=i
            elif second>=i:
                second=i
            else:
                return True
        return False            