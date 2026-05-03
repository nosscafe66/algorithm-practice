// 問題 12: マージソート

function mergeSort(arr: number[]): number[] {
  return [];
}

function mergeSortAnswer(arr: number[]): number[] {
  if (arr.length <= 1) return arr;
  const mid = Math.floor(arr.length / 2);
  const left = mergeSortAnswer(arr.slice(0, mid));
  const right = mergeSortAnswer(arr.slice(mid));
  return mergeArrays(left, right);
}

function mergeArrays(left: number[], right: number[]): number[] {
  const result: number[] = [];
  let i = 0, j = 0;
  while (i < left.length && j < right.length) {
    if (left[i] <= right[j]) result.push(left[i++]);
    else result.push(right[j++]);
  }
  return [...result, ...left.slice(i), ...right.slice(j)];
}

console.log(mergeSort([5, 3, 1, 4, 2])); // [1, 2, 3, 4, 5]
