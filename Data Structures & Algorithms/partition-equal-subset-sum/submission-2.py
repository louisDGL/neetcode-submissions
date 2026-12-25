class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        
        target = sum(nums) // 2
        dp = [False] * (target + 1)

        dp[0] = True    # On peut former 0 avec 0 chiffres

        for num in nums:
            for j in range(len(dp) - 1, num - 1, -1):
                dp[j] = dp[j] or dp[j - num]
        return dp[-1]