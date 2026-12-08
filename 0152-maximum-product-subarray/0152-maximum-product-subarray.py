class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res = max(nums)
        curMin, curMax = 1,1

        for n in nums:
            temp = n*curMax

            curMax = max(n*curMin,n*curMax,n)
            curMin = min(temp,n*curMin,n)
            res = max(res,curMax)
        return res