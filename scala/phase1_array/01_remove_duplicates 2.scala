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
