# ============================================================
# 問題 22: DFS（深さ優先探索）
# ============================================================
# グラフの全ノードを訪問する
# 入力: graph = {0:[1,2], 1:[3], 2:[3], 3:[]}, start=0
# 出力: [0, 1, 3, 2]  (訪問順)
# ============================================================

# 【Step 2】自分で実装する
def dfs(graph: dict, start: int) -> list:
    pass


def dfs_answer(graph: dict, start: int) -> list:
    visited = []
    seen = {}

    def _dfs(node):
        if node in seen:
            return
        seen[node] = True
        visited.append(node)
        for neighbor in graph[node]:
            _dfs(neighbor)

    _dfs(start)
    return visited
# 計算量: O(V + E)  V=頂点数, E=辺の数


if __name__ == "__main__":
    graph = {0: [1, 2], 1: [3], 2: [3], 3: []}
    print(dfs(graph, 0))  # [0, 1, 3, 2]
