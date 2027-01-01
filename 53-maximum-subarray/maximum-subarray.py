class Solution(object):
    def maxSubArray(self, nums):
        nmax = float('-inf')
        nsum = 0

        for i in range(len(nums)):
            nsum += nums[i]

            if nsum > nmax:
                nmax = nsum

            if nsum < 0:
                nsum = 0
        return nmax