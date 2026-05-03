// 問題 24: DP — コイン問題

function coinChange(coins: number[], amount: number): number {
  return -1;
}

function coinChangeAnswer(coins: number[], amount: number): number {
  const dp = new Array(amount + 1).fill(Infinity);
  dp[0] = 0;

  for (let i = 1; i <= amount; i++) {
    for (const coin of coins) {
      if (coin <= i) {
        dp[i] = Math.min(dp[i], dp[i - coin] + 1);
      }
    }
  }
  return dp[amount] === Infinity ? -1 : dp[amount];
}

console.log(coinChange([1, 5, 10, 50], 36)); // 5
console.log(coinChange([2], 3));             // -1
