# ============================================================
# 問題 17: キュー（Queue）
# ============================================================
# FIFO: First In First Out（先入れ先出し）
# 操作: enqueue(追加), dequeue(取り出し), is_empty
# ============================================================

class Queue:
    # 【Step 2】自分で実装する
def __init__(self):
        self.data = []

    def enqueue(self, val):
        pass

    def dequeue(self):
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
class QueueAnswer:
    def __init__(self):
        self.data = []

    def enqueue(self, val):
        self.data.append(val)       # 末尾に追加

    def dequeue(self):
        if self.is_empty():
            return None
        return self.data.pop(0)     # 先頭から取り出し

    def is_empty(self) -> bool:
        return len(self.data) == 0


if __name__ == "__main__":
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    print(q.dequeue())    # 1
    print(q.dequeue())    # 2
    print(q.is_empty())   # False
