# 題目：給兩個字串 s 和 t，判斷 t 是不是 s 的變位詞（anagram），回傳 True 或 False。變位詞的意思是兩個字串用到的字母一樣，每個字母出現的次數也一樣，只是順序不同。
"""""
例子：

s = "anagram"、t = "nagaram" → True
s = "rat"、t = "car" → False
"""

def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    counts: dict[str, int] = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for ch in t:
        counts[ch] = counts.get(ch, 0) - 1
        if counts[ch] < 0:
            return False
    return True