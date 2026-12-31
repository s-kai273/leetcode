class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        INF = float("inf")
        n = len(nums)
        dp = [INF] * (n + 1)
        dp[0] = -INF

        for i in range(n):
            for l in range(1, n + 1):
                if dp[l - 1] < nums[i]:
                    dp[l] = min(dp[l], nums[i])
                if dp[l] == INF:
                    break

        max_len = 0
        for l in range(1, n + 1):
            if dp[l] == INF:
                break
            max_len = l
        return max_len
