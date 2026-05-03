# ============================================================
# 問題 15: 二分探索
# ============================================================
# 入力: [1, 2, 3, 4, 5, 6, 7, 8, 9], target=6
# 出力: 5  (インデックス)
# 前提: 配列はソート済み
# ============================================================

# 考え方:
#   中央を見て、目的値より大きいか小さいか判断
#   → 半分を捨てる → これを繰り返す

# 【Step 2】自分で実装する
def binary_search(arr: list, target: int) -> int:
    pass


def binary_search_answer(arr: list, target: int) -> int:
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1   # 左半分を捨てる
        else:
            right = mid - 1  # 右半分を捨てる

    return -1
# 計算量: O(log n)


if __name__ == "__main__":
    print(binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9], 6))  # 5
    print(binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9], 10)) # -1
