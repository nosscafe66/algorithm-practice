// ============================================================
// 問題 01: 重複を除いた配列を返す
// 入力: [1, 2, 2, 3, 4, 4, 5]
// 出力: [1, 2, 3, 4, 5]
// ============================================================

function removeDuplicates(arr: number[]): number[] {
  // ここに実装
  return [];
}

// --- 解答例 ---
function removeDuplicatesAnswer(arr: number[]): number[] {
  const seen = new Map<number, boolean>();
  const output: number[] = [];
  for (const v of arr) {
    if (!seen.has(v)) {
      output.push(v);
      seen.set(v, true);
    }
  }
  return output;
}

console.log(removeDuplicates([1, 2, 2, 3, 4, 4, 5])); // [1, 2, 3, 4, 5]
