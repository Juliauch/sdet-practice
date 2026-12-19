import pytest
from leetcode.contains_duplicate import contains_duplicate



@pytest.mark.parametrize(
    "nums, expected",
    [
        pytest.param([1, 2, 3, 1], True, id="basic"),
        pytest.param([1, 2, 3, 4], False, id="no_duplicates"),
        pytest.param([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True, id="min_size_duplicate"),
        pytest.param([], False, id="empty_list"),
        pytest.param([0], False, id="single_element"),
        pytest.param([-1, -2, -3, -1], True, id="negative_duplicates"),
        pytest.param([1, 1], True, id="two_elements_duplicates"),
        pytest.param([1, 2, 3, 4, 4], True, id="last_two_duplicates"),
    ],
)
def test_contains_duplicate(nums, expected):
    assert contains_duplicate(nums) == expected

