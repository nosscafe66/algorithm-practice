# ============================================================
# 問題 21: 二ポインタ
# ============================================================
# ソート済み配列から合計がtargetになるペアを返す
# 入力: [1, 2, 3, 4, 6], target=6
# 出力: (2, 4)
# ============================================================

# 【Step 2】自分で実装する
def two_sum_sorted(arr: list, target: int) -> tuple:
    pass


def two_sum_sorted_answer(arr: list, target: int) -> tuple:
    left, right = 0, len(arr) - 1
    while left < right:
        s = arr[left] + arr[right]
        if s == target:
            return (arr[left], arr[right])
        elif s < target:
            left += 1
        else:
            right -= 1
    return None
# 計算量: O(n)


if __name__ == "__main__":
    print(two_sum_sorted([1, 2, 3, 4, 6], 6))  # (2, 4)
