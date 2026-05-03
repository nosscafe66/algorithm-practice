# ============================================================
# 問題 09: 文字列を逆順にする（再帰で）
# ============================================================
# 入力: "hello"
# 出力: "olleh"
# 制約: [::-1] は使わない
# ============================================================

# 【Step 2】自分で実装する
def reverse_string(s: str) -> str:
    pass


def reverse_string_answer(s: str) -> str:
    if len(s) <= 1:    # ベースケース
        return s
    return reverse_string_answer(s[1:]) + s[0]  # 末尾に先頭文字を付ける
# 計算量: O(n)


if __name__ == "__main__":
    print(reverse_string("hello"))   # "olleh"
    print(reverse_string("a"))       # "a"
    print(reverse_string(""))        # ""
