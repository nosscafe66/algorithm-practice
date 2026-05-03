# ============================================================
# 問題 10: バブルソート
# ============================================================
# 入力: [5, 3, 1, 4, 2]
# 出力: [1, 2, 3, 4, 5]
# ============================================================

# 考え方: 隣同士を比べて大きい方を右に押し出す。これを繰り返す。

# 【Step 2】自分で実装する
def bubble_sort(arr: list) -> list:
    pass


def bubble_sort_answer(arr: list) -> list:
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
# 計算量: O(n²)


if __name__ == "__main__":
    print(bubble_sort([5, 3, 1, 4, 2]))  # [1, 2, 3, 4, 5]
