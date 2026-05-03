# ============================================================
# 問題 11: 選択ソート
# ============================================================
# 入力: [5, 3, 1, 4, 2]
# 出力: [1, 2, 3, 4, 5]
# ============================================================

# 考え方: 未ソート部分から最小値を選んで先頭と交換する。

# 【Step 2】自分で実装する
def selection_sort(arr: list) -> list:
    pass


def selection_sort_answer(arr: list) -> list:
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
# 計算量: O(n²)


if __name__ == "__main__":
    print(selection_sort([5, 3, 1, 4, 2]))  # [1, 2, 3, 4, 5]
