import pytest

from problems.p00416_partition_equal_subset_sum import Solution


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 4], True),
        ([1, 2, 3, 4, 5], False),
    ],
)
def test_partition_equal_subset_sum(nums, expected):
    solution = Solution()
    assert solution.canPartition(nums) == expected
