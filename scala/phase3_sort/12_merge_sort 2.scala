object MergeSort {

  def mergeSort(arr: List[Int]): List[Int] = {
    List()
  }

  def mergeSortAnswer(arr: List[Int]): List[Int] = arr match {
    case Nil | _ :: Nil => arr
    case _ =>
      val (left, right) = arr.splitAt(arr.length / 2)
      mergeArrays(mergeSortAnswer(left), mergeSortAnswer(right))
  }

  def mergeArrays(left: List[Int], right: List[Int]): List[Int] =
    (left, right) match {
      case (Nil, r) => r
      case (l, Nil) => l
      case (lh :: lt, rh :: rt) =>
        if (lh <= rh) lh :: mergeArrays(lt, right)
        else rh :: mergeArrays(left, rt)
    }

  def main(args: Array[String]): Unit = {
    println(mergeSort(List(5, 3, 1, 4, 2))) // List(1, 2, 3, 4, 5)
  }
}
