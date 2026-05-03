# ============================================================
# 問題 16: スタック（Stack）
# ============================================================
# LIFO: Last In First Out（後入れ先出し）
# 操作: push(追加), pop(取り出し), peek(先頭確認), is_empty
# ============================================================

class Stack:
    def __init__(self):
        self.data = []

    def push(self, val):
        pass

    def pop(self):
        pass

    def peek(self):
        pass

    def is_empty(self) -> bool:
        pass


# --- 解答例 ---
class StackAnswer:
    def __init__(self):
        self.data = []

    def push(self, val):
        self.data.append(val)

    def pop(self):
        if self.is_empty():
            return None
        return self.data.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.data[-1]

    def is_empty(self) -> bool:
        return len(self.data) == 0


if __name__ == "__main__":
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    print(s.peek())   # 3
    print(s.pop())    # 3
    print(s.pop())    # 2
    print(s.is_empty())  # False
