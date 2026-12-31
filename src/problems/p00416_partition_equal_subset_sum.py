class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        nums_sum = sum(nums)
        if nums_sum % 2 == 1:
            return False

        target = nums_sum // 2
        dp = [False] * (target + 1)
        dp[0] = True

        for n in nums:
            for i in range(target, -1, -1):
                if i + n > target or not dp[i]:
                    continue
                dp[i + n] = True

        return dp[target]
