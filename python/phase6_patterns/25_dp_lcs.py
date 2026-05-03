# ============================================================
# 問題 25: DP — 最長共通部分列（LCS）
# ============================================================
# 二つの文字列の最長共通部分列の長さを返す
# 入力: "ABCBDAB", "BDCAB"
# 出力: 4  ("BCAB" or "BDAB")
# ============================================================

# 【Step 2】自分で実装する
def lcs(s1: str, s2: str) -> int:
    pass


def lcs_answer(s1: str, s2: str) -> int:
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]
# 計算量: O(m × n)


if __name__ == "__main__":
    print(lcs("ABCBDAB", "BDCAB"))  # 4
    print(lcs("ABC", "AC"))         # 2
