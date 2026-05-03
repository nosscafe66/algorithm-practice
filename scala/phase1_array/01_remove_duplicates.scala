// ============================================================
// 問題 01: 重複を除いた配列を返す
// 入力: List(1, 2, 2, 3, 4, 4, 5)
// 出力: List(1, 2, 3, 4, 5)
// ============================================================

object RemoveDuplicates {

  def removeDuplicates(arr: List[Int]): List[Int] = {
    // ここに実装
    List()
  }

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
  def removeDuplicatesAnswer(arr: List[Int]): List[Int] = {
    def loop(remaining: List[Int], seen: Set[Int], acc: List[Int]): List[Int] =
      remaining match {
        case Nil => acc.reverse
        case head :: tail =>
          if (seen.contains(head)) loop(tail, seen, acc)
          else loop(tail, seen + head, head :: acc)
      }
    loop(arr, Set.empty, List.empty)
  }
  // 計算量: O(n)

  def main(args: Array[String]): Unit = {
    println(removeDuplicates(List(1, 2, 2, 3, 4, 4, 5))) // List(1, 2, 3, 4, 5)
  }
}
