class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_dp, min_dp = nums[0], nums[0]
        max_product = max_dp
        for i in range(1, len(nums)):
            n = nums[i]
            max_ndp = max(n, max_dp * n, min_dp * n)
            min_ndp = min(n, max_dp * n, min_dp * n)
            max_dp, min_dp = max_ndp, min_ndp
            max_product = max(max_product, max_dp)
        return max_product
