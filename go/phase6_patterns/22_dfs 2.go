package main

import "fmt"

// 問題 22: DFS（深さ優先探索）

func dfs(graph map[int][]int, start int) []int {
	return nil
}

func dfsAnswer(graph map[int][]int, start int) []int {
	visited := []int{}
	seen := make(map[int]bool)

	var _dfs func(node int)
	_dfs = func(node int) {
		if seen[node] { return }
		seen[node] = true
		visited = append(visited, node)
		for _, neighbor := range graph[node] {
			_dfs(neighbor)
		}
	}

	_dfs(start)
	return visited
}

func main() {
	graph := map[int][]int{0: {1, 2}, 1: {3}, 2: {3}, 3: {}}
	fmt.Println(dfs(graph, 0)) // [0 1 3 2]
}
