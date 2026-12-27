import pytest

from problems.p00139_word_break import Solution


@pytest.mark.parametrize(
    "s, wordDict, expected",
    [
        ("neetcode", ["neet", "code"], True),
        ("applepenapple", ["apple", "pen", "ape"], True),
        ("catsincars", ["cats", "cat", "sin", "in", "car"], False),
    ],
)
def test_word_break(s, wordDict, expected):
    solution = Solution()
    assert solution.wordBreak(s, wordDict) == expected
