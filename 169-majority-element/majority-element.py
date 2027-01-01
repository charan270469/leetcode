class Solution(object):
    def majorityElement(self, nums):
        el = 0
        ct = 0

        for i in range(len(nums)):
            if ct == 0:
                ct = 1
                el = nums[i]
            elif nums[i] == el:
                ct += 1
            else:
                ct -= 1
        ct1=0
        for i in nums:
            if i == i:
                ct1+=1
        if ct1 > len(nums)//2:
            return el
        return -1