# ============================================================
# 問題 19: 二分探索木（Binary Search Tree）
# ============================================================
# 左 < 親 < 右 の関係を常に保つ木構造
# 操作: insert(挿入), search(探索)
# ============================================================

class BSTNode:
    # 【Step 2】自分で実装する
def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, val):
        pass

    def search(self, val) -> bool:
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
class BSTAnswer:
    def __init__(self):
        self.root = None

    def insert(self, val):
        self.root = self._insert(self.root, val)

    def _insert(self, node, val):
        if not node:
            return BSTNode(val)
        if val < node.val:
            node.left = self._insert(node.left, val)
        elif val > node.val:
            node.right = self._insert(node.right, val)
        return node

    def search(self, val) -> bool:
        return self._search(self.root, val)

    def _search(self, node, val) -> bool:
        if not node:
            return False
        if val == node.val:
            return True
        if val < node.val:
            return self._search(node.left, val)
        return self._search(node.right, val)
# 計算量: 平均O(log n)、最悪O(n)


if __name__ == "__main__":
    bst = BST()
    for v in [5, 3, 7, 1, 4, 6, 8]:
        bst.insert(v)
    print(bst.search(4))   # True
    print(bst.search(9))   # False
