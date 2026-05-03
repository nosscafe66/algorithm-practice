# ============================================================
# 問題 18: リンクリスト（Linked List）
# ============================================================
# 各ノードが次のノードへの参照を持つ構造
# 操作: append(末尾追加), prepend(先頭追加), delete(削除), print_list
# ============================================================

class Node:
    # 【Step 2】自分で実装する
def __init__(self, val):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, val):
        pass

    def prepend(self, val):
        pass

    def delete(self, val):
        pass

    def print_list(self):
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
class LinkedListAnswer:
    def __init__(self):
        self.head = None

    def append(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def prepend(self, val):
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node

    def delete(self, val):
        if not self.head:
            return
        if self.head.val == val:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next:
            if curr.next.val == val:
                curr.next = curr.next.next
                return
            curr = curr.next

    def print_list(self):
        curr = self.head
        result = []
        while curr:
            result.append(str(curr.val))
            curr = curr.next
        print(" -> ".join(result))


if __name__ == "__main__":
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.print_list()   # 1 -> 2 -> 3
    ll.prepend(0)
    ll.print_list()   # 0 -> 1 -> 2 -> 3
    ll.delete(2)
    ll.print_list()   # 0 -> 1 -> 3
