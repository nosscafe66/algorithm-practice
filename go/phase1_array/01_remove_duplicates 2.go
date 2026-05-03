package main

import "fmt"

// 問題 01: 重複を除いた配列を返す
// 入力: []int{1, 2, 2, 3, 4, 4, 5}
// 出力: []int{1, 2, 3, 4, 5}

// 手順:
// -
// -

func removeDuplicates(arr []int) []int {
	// ここに実装
	return nil
}

// --- 解答例 ---
func removeDuplicatesAnswer(arr []int) []int {
	seen := make(map[int]bool)
	output := []int{}
	for _, v := range arr {
		if !seen[v] {
			output = append(output, v)
			seen[v] = true
		}
	}
	return output
}
// 計算量: O(n)

func main() {
	fmt.Println(removeDuplicates([]int{1, 2, 2, 3, 4, 4, 5})) // [1 2 3 4 5]
	fmt.Println(removeDuplicates([]int{5, 5, 5}))              // [5]
}
