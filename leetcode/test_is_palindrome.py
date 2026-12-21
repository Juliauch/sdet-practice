import pytest
from leetcode.is_palindrome import is_palindrome


@pytest.mark.parametrize(
    "x, expected",
    [
        pytest.param("aba", True, id="basic"),
        pytest.param("A man, a plan, a canal: Panama", True, id="punctuation_and_spaces"),
        pytest.param("race a car", False, id="not_palindrome"),
        pytest.param(" ", True, id="single_space"),
        pytest.param("0P", False, id="digit_not_skipped"),
        pytest.param("a", True, id="single_character"),
        pytest.param("ab", False, id="two_characters_not_palindrome"),
        pytest.param("aa", True, id="two_characters_palindrome"),
        pytest.param("Able was I ere I saw Elba", True, id="mixed_case"),
        pytest.param("No 'x' in Nixon", True, id="punctuation_and_case"),
        pytest.param("12321", True, id="numeric_palindrome"),
        pytest.param("12345", False, id="numeric_not_palindrome"),
        pytest.param(".,", True, id="only_symbols"),
    ],
)
def test_is_palindrome(x, expected):
    result = is_palindrome(x)
    assert result == expected