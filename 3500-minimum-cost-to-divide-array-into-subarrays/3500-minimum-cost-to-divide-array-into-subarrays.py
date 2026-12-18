class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)

        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        dp = [0] * (n + 1)
        total_cost = pref_cost[n]

        for i in range(n - 1, -1, -1):
            best = float("inf")
            for j in range(i + 1, n + 1):
                cur = (
                    (pref_nums[j] + k) * (pref_cost[j] - pref_cost[i])
                    + dp[j]
                    + k * (total_cost - pref_cost[j])
                )
                if cur < best:
                    best = cur
            dp[i] = best

        return dp[0]