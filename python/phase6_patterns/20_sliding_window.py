# ============================================================
# 問題 20: スライディングウィンドウ
# ============================================================
# 連続するk個の要素の合計の最大値を返す
# 入力: [2, 1, 5, 1, 3, 2], k=3
# 出力: 9  (5+1+3)
# ============================================================

# 【Step 2】自分で実装する
def max_sum_window(arr: list, k: int) -> int:
    pass


def max_sum_window_answer(arr: list, k: int) -> int:
    window_sum = sum(arr[:k])
    max_sum = window_sum

    for i in range(k, len(arr)):
        # 右に一つずらす：新しい要素を加えて古い要素を引く
        window_sum += arr[i] - arr[i - k]
        max_sum = max(max_sum, window_sum)

    return max_sum
# 計算量: O(n)


if __name__ == "__main__":
    print(max_sum_window([2, 1, 5, 1, 3, 2], 3))  # 9
