# 給整數陣列 nums 和 target，回傳加總等於 target 的兩個數的索引；保證剛好一組答案，同一個元素不能用兩次。
"""
方向	   提示
輸入的內容	數字有沒有可能是負數、0、重複的值?
輸入的大小	陣列最長多長?最短可能是幾個元素?
輸出的格式	回傳的兩個索引要照什麼順序?用 list 還是 tuple?
例外情況    題目說保證有解，如果實際上沒有解，要回傳什麼還是丟例外?

一般情況： nums=[2, 7, 11, 15]  target = 9
邊界： nums=[2, 3, 4]  target = 6
特殊值： nums=[3, 3]  target = 6, nums=[-1, -2, -3, -4, -5]  target = -8, nums=[0, 4, 3, 0]  target = 0
規模： nums=[1, 2]  target = 3, nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  target = 19
"""


import pytest
from leetcode.two_sum import two_sum


@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([-1, -2, -3, -4, -5], -8, [2, 4]),
        ([0, 4, 3, 0], 0, [0, 3]),
        ([1, 2], 3, [0, 1]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 19, [8, 9]),
    ],
    ids=["basic", "no_self_reuse", "duplicates", "negative",
         "zeros", "min_length", "answer_at_end"],
)
def test_two_sum(nums, target, expected):
    assert sorted(two_sum(nums, target)) == expected

def test_two_sum_large_input():
    nums = list(range(10_000))
    target = 19_997
    i, j = two_sum(nums, target)
    assert i != j
    assert nums[i] + nums[j] == target

def test_two_sum_no_solution():
    with pytest.raises(ValueError):
        two_sum([1, 2, 3], 100)