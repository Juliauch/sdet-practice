# 給一個整數陣列 nums，只要有任何數字出現兩次以上，就回傳 True；每個數字都不一樣，就回傳 False。
"""
[1, 2, 3, 1]  → True
[1, 2, 3, 4]  → False
"""

def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

