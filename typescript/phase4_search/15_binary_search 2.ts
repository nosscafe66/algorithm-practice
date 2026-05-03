// 問題 15: 二分探索

function binarySearch(arr: number[], target: number): number {
  return -1;
}

function binarySearchAnswer(arr: number[], target: number): number {
  let left = 0, right = arr.length - 1;
  while (left <= right) {
    const mid = Math.floor((left + right) / 2);
    if (arr[mid] === target) return mid;
    else if (arr[mid] < target) left = mid + 1;
    else right = mid - 1;
  }
  return -1;
}

console.log(binarySearch([1,2,3,4,5,6,7,8,9], 6));  // 5
console.log(binarySearch([1,2,3,4,5,6,7,8,9], 10)); // -1
