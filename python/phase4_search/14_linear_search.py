# ============================================================
# 問題 14: 線形探索
# ============================================================
# 入力: [3, 1, 4, 1, 5, 9], target=5
# 出力: 4  (インデックス)
# 出力: -1 (見つからない場合)
# ============================================================

# 【Step 2】自分で実装する
def linear_search(arr: list, target: int) -> int:
    pass


def linear_search_answer(arr: list, target: int) -> int:
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1
# 計算量: O(n)


if __name__ == "__main__":
    print(linear_search([3, 1, 4, 1, 5, 9], 5))   # 4
    print(linear_search([3, 1, 4, 1, 5, 9], 7))   # -1
