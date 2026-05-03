# ============================================================
# 問題 04: 偶数だけ返す
# ============================================================
# 入力: [1, 2, 3, 4, 5, 6]
# 出力: [2, 4, 6]
# 制約: filter() は使わない
# ============================================================

# 手順:
# -
# -

def filter_even(arr: list) -> list:
    pass


# --- 解答例 ---
def filter_even_answer(arr: list) -> list:
    output = []
    for num in arr:
        if num % 2 == 0:  # 2で割り切れる = 偶数
            output.append(num)
    return output
# 計算量: O(n)


if __name__ == "__main__":
    print(filter_even([1, 2, 3, 4, 5, 6]))  # [2, 4, 6]
    print(filter_even([1, 3, 5]))            # []
    print(filter_even([2, 4, 6]))            # [2, 4, 6]
