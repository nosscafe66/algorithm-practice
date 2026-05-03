object Factorial {

  def factorial(n: Int): Int = {
    // ここに実装
    0
  }

  def factorialAnswer(n: Int): Int =
    if (n <= 1) 1
    else n * factorialAnswer(n - 1)

  def main(args: Array[String]): Unit = {
    println(factorial(5)) // 120
    println(factorial(0)) // 1
  }
}
