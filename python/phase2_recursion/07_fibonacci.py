# ============================================================
# 問題 07: フィボナッチ数列のn番目を返す
# ============================================================
# 入力: 7
# 出力: 13  (1, 1, 2, 3, 5, 8, 13 ...)
# ============================================================

# 【Step 1】手順を日本語で書く（コードより先に）
# -
# -

# 【Step 2】自分で実装する
def fibonacci(n: int) -> int:
    pass


# 【Step 3】AIに同じ問題を投げてみる

# 【Step 4】比較して言語化する
# Q1. AIの実装と自分の実装で何が違った？
#     →
# Q2. AIが選んだ構造の理由を説明できるか？
#     →
# Q3. 計算量・可読性・実務での使いどころは？
#     →

# 【Step 5】設計判断を書く
# なぜこの実装を選ぶか:


# --- 解答例 (シンプルな再帰) ---
def fibonacci_answer(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci_answer(n - 1) + fibonacci_answer(n - 2)
# 計算量: O(2^n) ← 遅い！


# --- 発展: メモ化で高速化 ---
def fibonacci_memo(n: int, memo: dict = {}) -> int:
    if n <= 1:
        return n
    if n in memo:
        return memo[n]  # 計算済みなら再利用
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]
# 計算量: O(n) ← メモ化で劇的に改善


if __name__ == "__main__":
    print(fibonacci(7))   # 13
    print(fibonacci(10))  # 55
