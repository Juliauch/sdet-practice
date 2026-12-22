#給一個字串陣列 strs，回傳所有字串共同的最長前綴；沒有共同前綴就回傳空字串 ""。LeetCode 的限制：陣列長度 1～200，每個字串長度 0～200，只有小寫英文字母。
"""
["flower", "flow", "flight"] → "fl"
["dog", "racecar", "car"]    → ""
"""



def longest_common_prefix(strs: list[str]) -> str:
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix