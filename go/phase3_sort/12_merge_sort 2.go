package main

import "fmt"

// 問題 12: マージソート

func mergeSort(arr []int) []int {
	return nil
}

func mergeSortAnswer(arr []int) []int {
	if len(arr) <= 1 {
		return arr
	}
	mid := len(arr) / 2
	left := mergeSortAnswer(arr[:mid])
	right := mergeSortAnswer(arr[mid:])
	return mergeArrays(left, right)
}

func mergeArrays(left, right []int) []int {
	result := []int{}
	i, j := 0, 0
	for i < len(left) && j < len(right) {
		if left[i] <= right[j] {
			result = append(result, left[i])
			i++
		} else {
			result = append(result, right[j])
			j++
		}
	}
	result = append(result, left[i:]...)
	result = append(result, right[j:]...)
	return result
}

func main() {
	fmt.Println(mergeSort([]int{5, 3, 1, 4, 2})) // [1 2 3 4 5]
}
