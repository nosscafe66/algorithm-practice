object BinarySearch {

  def binarySearch(arr: Vector[Int], target: Int): Int = {
    -1
  }

  def binarySearchAnswer(arr: Vector[Int], target: Int): Int = {
    var left = 0
    var right = arr.length - 1
    while (left <= right) {
      val mid = (left + right) / 2
      if (arr(mid) == target) return mid
      else if (arr(mid) < target) left = mid + 1
      else right = mid - 1
    }
    -1
  }

  def main(args: Array[String]): Unit = {
    val arr = Vector(1, 2, 3, 4, 5, 6, 7, 8, 9)
    println(binarySearch(arr, 6))  // 5
    println(binarySearch(arr, 10)) // -1
  }
}
