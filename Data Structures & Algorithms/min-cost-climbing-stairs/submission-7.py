class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        if len(cost) == 0:
            return 0
        if len(cost) == 1:
            return 0
        if len(cost) == 2:
            return min(cost[0], cost[1]) 
        before = 0
        after = min(cost[0], cost[1])
        for i in range (len(cost) - 2):
            tmp = min(after + cost[i + 2], before + cost[i + 1])
            before = after
            after = tmp
        return after