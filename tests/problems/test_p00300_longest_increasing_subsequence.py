import pytest

from problems.p00300_longest_increasing_subsequence import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [([9, 1, 4, 2, 3, 3, 7], 4), ([0, 3, 1, 3, 2, 3], 4)],
)
def test_longest_increasing_subsequence(nums, expected):
    solution = Solution()
    assert solution.lengthOfLIS(nums) == expected
