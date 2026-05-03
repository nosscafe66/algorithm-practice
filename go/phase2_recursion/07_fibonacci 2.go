package main

import "fmt"

// 問題 07: フィボナッチ数列のn番目を返す

func fibonacci(n int) int {
	return 0
}

func fibonacciAnswer(n int) int {
	if n <= 1 {
		return n
	}
	return fibonacciAnswer(n-1) + fibonacciAnswer(n-2)
}

// メモ化版
func fibMemo(n int, memo map[int]int) int {
	if n <= 1 { return n }
	if v, ok := memo[n]; ok { return v }
	memo[n] = fibMemo(n-1, memo) + fibMemo(n-2, memo)
	return memo[n]
}

func main() {
	fmt.Println(fibonacci(7))  // 13
	fmt.Println(fibonacci(10)) // 55
}
