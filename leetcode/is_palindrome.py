# 題目：給一個字串 s，只看英文字母和數字，忽略大小寫，判斷正著讀和倒著讀是否相同。
"""
輸入	              結果
"Never odd or even"	 True
"hello"              False
" "	                 True（過濾後是空字串）
"""

def is_palindrome(s: str) -> bool:
    l = 0
    r = len(s) - 1                          # s_lower → s
    while l < r:
        while l < r and not s[l].isalnum():  # s_lower → s
            l += 1
        while l < r and not s[r].isalnum():  # s_lower → s
            r -= 1
        if s[l].lower() != s[r].lower():     # 比對時才轉小寫
            return False
        l += 1
        r -= 1
    return True