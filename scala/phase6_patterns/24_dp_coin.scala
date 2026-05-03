object CoinChange {

  def coinChange(coins: List[Int], amount: Int): Int = {
    -1
  }

  def coinChangeAnswer(coins: List[Int], amount: Int): Int = {
    val dp = Array.fill(amount + 1)(Int.MaxValue)
    dp(0) = 0

    for (i <- 1 to amount) {
      for (coin <- coins if coin <= i && dp(i - coin) != Int.MaxValue) {
        dp(i) = math.min(dp(i), dp(i - coin) + 1)
      }
    }

    if (dp(amount) == Int.MaxValue) -1 else dp(amount)
  }

  def main(args: Array[String]): Unit = {
    println(coinChange(List(1, 5, 10, 50), 36)) // 5
    println(coinChange(List(2), 3))             // -1
  }
}
