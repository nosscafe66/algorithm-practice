# ============================================================
# 問題 05: 二つの配列の共通要素を返す
# ============================================================
# 入力: [1, 2, 3, 4], [3, 4, 5, 6]
# 出力: [3, 4]
# ============================================================

# 手順:
# -
# -

def common_elements(arr1: list, arr2: list) -> list:
    pass


# --- 解答例 ---
def common_elements_answer(arr1: list, arr2: list) -> list:
    # arr1の要素をdictに記録
    seen = {}
    for num in arr1:
        seen[num] = True

    output = []
    for num in arr2:
        if num in seen:
            output.append(num)
            del seen[num]  # 重複して追加しない
    return output
# 計算量: O(n + m)


if __name__ == "__main__":
    print(common_elements([1, 2, 3, 4], [3, 4, 5, 6]))  # [3, 4]
    print(common_elements([1, 2], [3, 4]))               # []
    print(common_elements([1, 1, 2], [1, 2, 2]))         # [1, 2]
