# 題目：給一個字元陣列 s，原地（in-place）把它反轉。函式不回傳任何東西，額外空間只能用 O(1)。
"""
["h","e","l","l","o"]      → ["o","l","l","e","h"]
["H","a","n","n","a","h"]  → ["h","a","n","n","a","H"]
"""


def reverse_string(s: list[str]) -> None:
    left, right = 0, len(s) - 1
    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1
