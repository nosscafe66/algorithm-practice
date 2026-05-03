// 問題 06: 階乗（n!）を再帰で書く

function factorial(n: number): number {
  return 0;
}

function factorialAnswer(n: number): number {
  if (n <= 1) return 1;
  return n * factorialAnswer(n - 1);
}

console.log(factorial(5)); // 120
