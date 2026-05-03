# ============================================================
# 問題 13: クイックソート
# ============================================================
# 入力: [5, 3, 1, 4, 2]
# 出力: [1, 2, 3, 4, 5]
# ============================================================

# 考え方:
#   1. ピボット（基準値）を選ぶ
#   2. ピボットより小さいものを左、大きいものを右に分ける
#   3. それぞれを再帰的にソートする

# 【Step 2】自分で実装する
def quick_sort(arr: list) -> list:
    pass


def quick_sort_answer(arr: list) -> list:
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left  = [x for x in arr if x < pivot]
    mid   = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort_answer(left) + mid + quick_sort_answer(right)
# 計算量: 平均O(n log n)、最悪O(n²)


if __name__ == "__main__":
    print(quick_sort([5, 3, 1, 4, 2]))  # [1, 2, 3, 4, 5]
