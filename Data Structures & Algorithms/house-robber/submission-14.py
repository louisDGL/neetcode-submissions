class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[0], nums[1])
        
        before = nums[0]
        after = nums[1]
        for i in range (len(nums) - 2):
            tmp = max(before + nums[i + 2], after)
            before = max(after, before)
            after = tmp
        return after