package main

import "fmt"

// 問題 16: スタック

type Stack struct {
	data []int
}

func (s *Stack) Push(val int)      { /* 実装 */ }
func (s *Stack) Pop() int          { return 0 }
func (s *Stack) Peek() int         { return 0 }
func (s *Stack) IsEmpty() bool     { return true }

// 
// 【Step 3】AIに同じ問題を投げてみる
// 
// 【Step 4】比較して言語化する
// Q1. AIの実装と自分の実装で何が違った？
//     →
// Q2. AIが選んだ構造の理由を説明できるか？
//     →
// Q3. 計算量・可読性・実務での使いどころは？
//     →
// 
// 【Step 5】設計判断を書く
// なぜこの実装を選ぶか:
// 
// --- 解答例 ---
type StackAnswer struct {
	data []int
}

func (s *StackAnswer) Push(val int) {
	s.data = append(s.data, val)
}

func (s *StackAnswer) Pop() int {
	if s.IsEmpty() { return -1 }
	val := s.data[len(s.data)-1]
	s.data = s.data[:len(s.data)-1]
	return val
}

func (s *StackAnswer) Peek() int {
	if s.IsEmpty() { return -1 }
	return s.data[len(s.data)-1]
}

func (s *StackAnswer) IsEmpty() bool {
	return len(s.data) == 0
}

func main() {
	s := &Stack{}
	s.Push(1); s.Push(2); s.Push(3)
	fmt.Println(s.Peek()) // 3
	fmt.Println(s.Pop())  // 3
	fmt.Println(s.Pop())  // 2
}
