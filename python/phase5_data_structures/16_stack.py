# ============================================================
# 問題 16: スタック（Stack）
# ============================================================
# LIFO: Last In First Out（後入れ先出し）
# 操作: push(追加), pop(取り出し), peek(先頭確認), is_empty
# ============================================================

class Stack:
    # 【Step 2】自分で実装する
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


# 【Step 3】AIに同じ問題を投げてみる

# 【Step 4】比較して言語化する
# Q1. AIの実装と自分の実装で何が違った？
#     →
# Q2. AIが選んだ構造の理由を説明できるか？
#     →
# Q3. 計算量・可読性・実務での使いどころは？
#     →

# 【Step 5】設計判断を書く
# なぜこの実装を選ぶか:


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
