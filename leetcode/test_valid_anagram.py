# 題目：給兩個字串 s 和 t，判斷 t 是不是 s 的變位詞（anagram），回傳 True 或 False。變位詞的意思是兩個字串用到的字母一樣，每個字母出現的次數也一樣，只是順序不同。
"""""
例子：

s = "anagram"、t = "nagaram" → True
s = "rat"、t = "car" → False
"""



import pytest
from leetcode.valid_anagram import is_anagram

# 兩個字串小技巧：LONG[::-1] 是把字串整個反轉；LONG[:-1] + "c" 是去掉最後一個字，再補上 c。
LONG = "a" * 25_000 + "b" * 25_000
@pytest.mark.parametrize(
    "s, t, expected",
    [
        pytest.param("anagram", "nagaram", True, id="basic"),
        pytest.param("listen", "silent", True, id="listen_silent"),
        pytest.param("rat", "car", False, id="different_letters"),
        pytest.param("acc", "abc", False, id="acc_abc"),
        pytest.param("hello", "bello", False, id="one_letter_diff"),
        pytest.param("aacc", "ccac", False, id="same_letters_diff_counts"),
        pytest.param("ab", "abc", False, id="different_length"),
        pytest.param("a", "a", True, id="single_same"),
        pytest.param("a", "b", False, id="single_diff"),
        pytest.param(LONG, LONG[::-1], True, id="large_true"),
        pytest.param(LONG, LONG[:-1] + "c", False, id="large_one_char_diff"),
    ],
)
def test_is_anagram(s, t, expected):
    assert is_anagram(s, t) == expected

# def test_is_anagram_large_true():
#     s = "a" * 25_000 + "b" * 25_000
#     t = "b" * 25_000 + "a" * 25_000
#     assert is_anagram(s, t) is True


# def test_is_anagram_large_one_char_diff():
#     s = "a" * 25_000 + "b" * 25_000
#     t = "b" * 25_000 + "a" * 24_999 + "c"
#     assert is_anagram(s, t) is False