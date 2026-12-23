import pytest

from problems.p00152_maximum_product_subarray import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([2, 4, -3, 5], 8),
        ([-3, 0, -2], 0),
    ],
)
def test_maximum_product_subarray(nums, expected):
    solution = Solution()
    assert solution.maxProduct(nums) == expected
