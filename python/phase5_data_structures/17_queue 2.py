# ============================================================
# 問題 17: キュー（Queue）
# ============================================================
# FIFO: First In First Out（先入れ先出し）
# 操作: enqueue(追加), dequeue(取り出し), is_empty
# ============================================================

class Queue:
    def __init__(self):
        self.data = []

    def enqueue(self, val):
        pass

    def dequeue(self):
        pass

    def is_empty(self) -> bool:
        pass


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
