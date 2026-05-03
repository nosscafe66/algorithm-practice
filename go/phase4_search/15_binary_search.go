package main

import "fmt"

// 問題 15: 二分探索

func binarySearch(arr []int, target int) int {
	return -1
}

func binarySearchAnswer(arr []int, target int) int {
	left, right := 0, len(arr)-1
	for left <= right {
		mid := (left + right) / 2
		if arr[mid] == target {
			return mid
		} else if arr[mid] < target {
			left = mid + 1
		} else {
			right = mid - 1
		}
	}
	return -1
}

func main() {
	fmt.Println(binarySearch([]int{1, 2, 3, 4, 5, 6, 7, 8, 9}, 6))  // 5
	fmt.Println(binarySearch([]int{1, 2, 3, 4, 5, 6, 7, 8, 9}, 10)) // -1
}
