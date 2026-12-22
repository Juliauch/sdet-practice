import pytest
from leetcode.first_uniq_char import first_uniq_char



@pytest.mark.parametrize(
    "s, expected",
    [
        pytest.param("leetcode", 0, id="basic"),
        pytest.param("loveleetcode", 2, id="first_unique_in_middle"),
        pytest.param("aabb", -1, id="no_unique"),
        pytest.param("a", 0, id="single_char"),
        pytest.param("aa", -1, id="two_same_chars"),
        pytest.param("ab", 0, id="two_different_chars"),
        pytest.param("aabbccddeeffg", 12, id="unique_at_end"),
        pytest.param("gabcdefg", 1, id="first_char_repeats_later"),
    ],
)
def test_first_uniq_char(s, expected):
    result = first_uniq_char(s)
    assert result == expected



def test_first_uniq_char_large_input():
    # 規模：10^5 個字元，唯一的字元在最後
    s = "a" * (10**5 - 1) + "z"
    assert first_uniq_char(s) == 10**5 - 1

