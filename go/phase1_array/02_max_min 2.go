package main

import "fmt"

// 問題 02: 最大値・最小値を返す
// 制約: sort パッケージは使わない

func maxMin(arr []int) (int, int) {
	return 0, 0
}

func maxMinAnswer(arr []int) (int, int) {
	maxVal, minVal := arr[0], arr[0]
	for _, v := range arr[1:] {
		if v > maxVal { maxVal = v }
		if v < minVal { minVal = v }
	}
	return maxVal, minVal
}

func main() {
	max, min := maxMin([]int{3, 1, 4, 1, 5, 9, 2, 6})
	fmt.Printf("max=%d, min=%d\n", max, min) // max=9, min=1
}
