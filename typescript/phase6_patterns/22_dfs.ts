// 問題 22: DFS（深さ優先探索）

function dfs(graph: Record<number, number[]>, start: number): number[] {
  return [];
}

function dfsAnswer(graph: Record<number, number[]>, start: number): number[] {
  const visited: number[] = [];
  const seen = new Set<number>();

  function _dfs(node: number): void {
    if (seen.has(node)) return;
    seen.add(node);
    visited.push(node);
    for (const neighbor of graph[node]) {
      _dfs(neighbor);
    }
  }

  _dfs(start);
  return visited;
}

const graph = { 0: [1, 2], 1: [3], 2: [3], 3: [] };
console.log(dfs(graph, 0)); // [0, 1, 3, 2]
