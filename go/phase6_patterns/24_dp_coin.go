package main

import "fmt"

// 問題 24: DP — コイン問題

func coinChange(coins []int, amount int) int {
	return -1
}

func coinChangeAnswer(coins []int, amount int) int {
	dp := make([]int, amount+1)
	for i := range dp { dp[i] = amount + 1 }
	dp[0] = 0

	for i := 1; i <= amount; i++ {
		for _, coin := range coins {
			if coin <= i && dp[i-coin]+1 < dp[i] {
				dp[i] = dp[i-coin] + 1
			}
		}
	}

	if dp[amount] > amount { return -1 }
	return dp[amount]
}

func main() {
	fmt.Println(coinChange([]int{1, 5, 10, 50}, 36)) // 5
	fmt.Println(coinChange([]int{2}, 3))             // -1
}
