class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        nums_sum = sum(nums)
        if nums_sum % 2 == 1:
            return False

        target = nums_sum // 2
        dp = [False] * (target + 1)
        dp[0] = True

        for n in nums:
            ndp = dp.copy()
            for i, state in enumerate(dp):
                if i + n > target or not state:
                    continue
                ndp[i + n] = True
            dp = ndp

        return dp[target]
