# ============================================================
# 問題 23: BFS（幅優先探索）
# ============================================================
# スタートから各ノードへの最短距離を返す
# 入力: graph = {0:[1,2], 1:[3], 2:[3], 3:[]}, start=0
# 出力: {0:0, 1:1, 2:1, 3:2}
# ============================================================

from collections import deque

# 【Step 2】自分で実装する
def bfs(graph: dict, start: int) -> dict:
    pass


def bfs_answer(graph: dict, start: int) -> dict:
    dist = {start: 0}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)

    return dist
# 計算量: O(V + E)


if __name__ == "__main__":
    graph = {0: [1, 2], 1: [3], 2: [3], 3: []}
    print(bfs(graph, 0))  # {0: 0, 1: 1, 2: 1, 3: 2}
