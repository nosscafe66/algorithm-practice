# ============================================================
# 問題 12: マージソート
# ============================================================
# 入力: [5, 3, 1, 4, 2]
# 出力: [1, 2, 3, 4, 5]
# ============================================================

# 考え方:
#   1. 配列を半分に分ける
#   2. それぞれを再帰的にソートする
#   3. ソート済みの二つをマージする

# 【Step 2】自分で実装する
def merge_sort(arr: list) -> list:
    pass


def merge_sort_answer(arr: list) -> list:
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort_answer(arr[:mid])
    right = merge_sort_answer(arr[mid:])
    return merge(left, right)


def merge(left: list, right: list) -> list:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
# 計算量: O(n log n)


if __name__ == "__main__":
    print(merge_sort([5, 3, 1, 4, 2]))  # [1, 2, 3, 4, 5]
