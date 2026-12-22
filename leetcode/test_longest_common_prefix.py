import pytest
from leetcode.longest_common_prefix import longest_common_prefix


@pytest.mark.parametrize(
    "strs, expected",
    [
        # 正向／反向
        pytest.param(["flower", "flow", "flight"], "fl", id="basic"),
        pytest.param(["dog", "racecar", "car"], "", id="no_common_prefix"),
        # 大小邊界
        pytest.param(["single"], "single", id="single_string"),
        pytest.param(["", "", ""], "", id="all_empty_strings"),
        # 位置邊界
        pytest.param(["", "a", "ab"], "", id="empty_string_first"),
        pytest.param(["a", "", "ab"], "", id="empty_string_middle"),
        pytest.param(["ab", "a", ""], "", id="empty_string_last"),
        pytest.param(["a", "ab", "abc"], "a", id="shortest_first"),
        pytest.param(["abc", "ab", "a"], "a", id="shortest_last"),
        pytest.param(["a" * 200, "a" * 199 + "b"], "a" * 199, id="differ_at_last_char"),
        # 多重情況
        pytest.param(["a", "a", "a"], "a", id="all_same"),
        # 規模
        pytest.param(["a" * 200] * 200, "a" * 200, id="max_size"),
    ],
)
def test_longest_common_prefix(strs, expected):
    result = longest_common_prefix(strs)
    assert result == expected