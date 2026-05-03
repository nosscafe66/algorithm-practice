package main

import "fmt"

// 問題 06: 階乗（n!）を再帰で書く

func factorial(n int) int {
	return 0
}

func factorialAnswer(n int) int {
	if n <= 1 {
		return 1
	}
	return n * factorialAnswer(n-1)
}

func main() {
	fmt.Println(factorial(5))  // 120
	fmt.Println(factorial(0))  // 1
}
