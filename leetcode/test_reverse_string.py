import pytest
from leetcode.reverse_string import reverse_string


@pytest.mark.parametrize(
    "s, expected",
    [
        pytest.param(["h", "e", "l", "l", "o"], ["o", "l", "l", "e", "h"], id="normal_odd_length"),
        pytest.param(["H", "a", "n", "n", "a", "h"], ["h", "a", "n", "n", "a", "H"], id="value_case_preserved"),
        pytest.param(["a"], ["a"], id="size_single"),
        pytest.param([], [], id="size_empty"),
        pytest.param(["a", "b"], ["b", "a"], id="size_min_swap_even"),
        pytest.param(["a", "b", "c"], ["c", "b", "a"], id="position_odd_middle_fixed"),
    ],
)
def test_reverse_string(s, expected):
    result = reverse_string(s)
    assert result is None
    assert s == expected