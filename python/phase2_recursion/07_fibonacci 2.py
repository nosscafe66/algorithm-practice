# ============================================================
# 問題 07: フィボナッチ数列のn番目を返す
# ============================================================
# 入力: 7
# 出力: 13  (1, 1, 2, 3, 5, 8, 13 ...)
# ============================================================

# 手順:
# -
# -

def fibonacci(n: int) -> int:
    pass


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
