# 給一個字串 s，回傳第一個「只出現一次」的字元的索引；如果沒有這種字元，回傳 -1。LeetCode 原題保證 s 只有小寫英文字母，長度 1 到 10⁵。
"""
正向："leetcode"     → 0
反向："aabb"         → -1
異值： “a”, "aaaaa"
範圍： f"a"*10^5-a+z"
多組："loveleetcode" → 2

"""

def first_uniq_char(s: str) -> int:
    counts: dict[str, int] = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1