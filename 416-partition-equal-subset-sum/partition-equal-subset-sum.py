class Solution(object):
    def canPartition(self, nums):
        if sum(nums)%2 != 0:
            return False
        
        target = sum(nums) // 2

        dp = set()
        dp.add(0)

        for i in range(len(nums)-1,-1,-1):
            nextDp = set()
            for t in dp:
                nextDp.add(nums[i]+t)
                nextDp.add(t)
            dp = nextDp
        return True if target in dp else False

        