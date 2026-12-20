class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total_range = 0
        
        for i in range(n):
            min_val = nums[i]
            max_val = nums[i]
            for j in range(i, n):
                if nums[j] < min_val:
                    min_val = nums[j]
                if nums[j] > max_val:
                    max_val = nums[j]
                total_range += max_val - min_val
                
        return total_range
