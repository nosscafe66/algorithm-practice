# ============================================================
# 問題 02: 最大値・最小値を返す
# ============================================================
# 入力: [3, 1, 4, 1, 5, 9, 2, 6]
# 出力: (最大値=9, 最小値=1)
# 制約: max() min() は使わない
# ============================================================

# 手順:
# -入力したリストを順番に見ていく処理を実装していく。
# -一つずつ確認していく中で最大値と最小値を更新していく。毎回一つずつ確認する数が最初は最大値と最小値の両方になる。
# -最初に確認した数値が次の数よりも大きいか小さいかを確認する。

def max_min(arr: list) -> tuple:
    max_val = arr[0]
    min_val = arr[0]
    for num in arr[1:]:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num
    return max_val, min_val


# --- 解答例 ---
def max_min_answer(arr: list) -> tuple:
    max_val = arr[0]
    min_val = arr[0]
    for num in arr[1:]:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num
    return max_val, min_val
# 計算量: O(n)


if __name__ == "__main__":
    print(max_min([3, 1, 4, 1, 5, 9, 2, 6]))  # (9, 1)
    print(max_min([7]))                         # (7, 7)
