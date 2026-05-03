# ============================================================
# 問題 05: 二つの配列の共通要素を返す
# ============================================================
# 入力: [1, 2, 3, 4], [3, 4, 5, 6]
# 出力: [3, 4]
# ============================================================

# 【Step 1】手順を日本語で書く
# -
# -

# 【Step 2】自分で実装する
def common_elements(arr1: list, arr2: list) -> list:
    pass


# 【Step 3】AIに同じ問題を投げてみる

# 【Step 4】比較して言語化する
# Q1. AIはsetの積集合（&）を使ったか？計算量の差は？
#     →
# Q2. 重複を含む入力（[1,1,2]と[1,2,2]）の場合どう動く？
#     →
# Q3. SQLのINNER JOINと本質的に同じ操作か？
#     →

# 【Step 5】設計判断を書く
# なぜこの実装を選ぶか:


# --- 解答例 ---
def common_elements_answer(arr1: list, arr2: list) -> list:
    seen = {}
    for num in arr1:
        seen[num] = True
    output = []
    for num in arr2:
        if num in seen:
            output.append(num)
            del seen[num]
    return output
# 計算量: O(n + m)


if __name__ == "__main__":
    print(common_elements([1, 2, 3, 4], [3, 4, 5, 6]))  # [3, 4]
    print(common_elements([1, 2], [3, 4]))               # []
