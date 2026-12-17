class Solution(object):
    def dominantIndex(self, nums):
        m=max(nums)
        index=nums.index(m)
        for i in range(len(nums)):
            if i!=index and m<nums[i] *2:
                return -1
        return index