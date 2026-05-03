// ============================================================
// 問題 01: 重複を除いた配列を返す
// 入力: [1, 2, 2, 3, 4, 4, 5]
// 出力: [1, 2, 3, 4, 5]
// ============================================================

function removeDuplicates(arr: number[]): number[] {
  // ここに実装
  return [];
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
