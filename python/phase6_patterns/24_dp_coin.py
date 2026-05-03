# ============================================================
# 問題 24: DP — コイン問題
# ============================================================
# 最小枚数で金額を作る
# 入力: coins=[1,5,10,50], amount=36
# 出力: 4  (10+10+10+5+1 ではなく 10+10+10+5+1=36 → 5枚... 再確認)
#       実際: 10+10+10+5+1=36 → 5枚
# ============================================================

# 【Step 2】自分で実装する
def coin_change(coins: list, amount: int) -> int:
    pass


def coin_change_answer(coins: list, amount: int) -> int:
    # dp[i] = 金額iを作るのに必要な最小枚数
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0  # 金額0は0枚で作れる

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    return dp[amount] if dp[amount] != float('inf') else -1
# 計算量: O(amount × コインの種類数)


if __name__ == "__main__":
    print(coin_change([1, 5, 10, 50], 36))  # 5 (10+10+10+5+1)
    print(coin_change([2], 3))              # -1 (作れない)
