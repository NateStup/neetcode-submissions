class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        l = 0
        maxSub = nums[0]
        curSum = 0

        for n in nums:
            if curSum < 0:
                curSum = 0
            curSum += n
            maxSub = max(maxSub, curSum)
            
        return maxSub