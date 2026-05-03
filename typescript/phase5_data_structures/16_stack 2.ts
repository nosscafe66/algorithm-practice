// 問題 16: スタック

class Stack<T> {
  private data: T[] = [];
  push(val: T): void { /* 実装 */ }
  pop(): T | null { return null; }
  peek(): T | null { return null; }
  isEmpty(): boolean { return true; }
}

// --- 解答例 ---
class StackAnswer<T> {
  private data: T[] = [];
  push(val: T): void { this.data.push(val); }
  pop(): T | null { return this.data.length ? this.data.pop()! : null; }
  peek(): T | null { return this.data.length ? this.data[this.data.length - 1] : null; }
  isEmpty(): boolean { return this.data.length === 0; }
}

const s = new Stack<number>();
s.push(1); s.push(2); s.push(3);
console.log(s.peek()); // 3
console.log(s.pop());  // 3
