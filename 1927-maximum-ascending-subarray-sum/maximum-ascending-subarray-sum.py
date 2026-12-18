class Solution(object):
    def maxAscendingSum(self, nums):
        sum = nums[0]
        prev = nums[0]
        max = 0

        for i in range(1, len(nums)):
            if nums[i] > prev:
                sum += nums[i]
                prev = nums[i]
            else:
                if sum > max:
                    max = sum
                sum = nums[i]
                prev = nums[i]
        if sum > max:
            max = sum
        return max