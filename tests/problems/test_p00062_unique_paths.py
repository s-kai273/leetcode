import pytest

from problems.p00062_unique_paths import Solution


@pytest.mark.parametrize(
    "m, n, expected",
    [(3, 6, 21), (3, 3, 6)],
)
def test_unique_paths(m, n, expected):
    solution = Solution()
    assert solution.uniquePaths(m, n) == expected
